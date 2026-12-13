#!/usr/bin/env python3
"""pool-ui — локальная страница ручного выбора пула (слово владельца 07.12.2026).

Что это: кликабельный список доступных провайдеров и конкретных моделей,
чекбоксы вкл/откл + перетаскивание порядка. Порядок списка владельца
становится порядком failover; выключенное ротатор не использует.

Канон:
- секретов НЕТ: страница показывает имена и здоровье, ключи не читаются;
- только локально: bind 127.0.0.1;
- состояние: control-plane/routing/pool.json — единственный писатель этот файл;
- список моделей: из контрольного каталога control-plane/live-model-catalog.json
  (свежая живая проба), здоровье — из control-plane/telemetry/provider-health.jsonl.

Запуск: python3 tools/key-rotator/pool-ui.py [--port 8765] [--no-browser]
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import threading
import webbrowser
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

TOOL_DIR = Path(__file__).resolve().parent
VAULT_ROOT = TOOL_DIR.parents[1]
POOL_PATH = VAULT_ROOT / "control-plane" / "routing" / "pool.json"
CATALOG_PATH = VAULT_ROOT / "control-plane" / "live-model-catalog.json"
STATIC_CATALOG_PATH = VAULT_ROOT / "control-plane" / "model-catalog.json"
HEALTH_PATH = VAULT_ROOT / "control-plane" / "telemetry" / "provider-health.jsonl"
INCIDENTS_PATH = VAULT_ROOT / "control-plane" / "telemetry" / "provider-incidents.jsonl"
GATEWAY_DB = VAULT_ROOT / ".local-share" / "newapi" / "one-api.db"

_LOCK = threading.Lock()


# ---------------------------------------------------------------- состояние

def model_names(models) -> list[str]:
    """Имена моделей из каталога: словарь {id: {...}} или список (строки/объекты)."""
    if isinstance(models, dict):
        return sorted(models)
    if isinstance(models, list):
        out = []
        for m in models:
            if isinstance(m, str):
                out.append(m)
            elif isinstance(m, dict):
                name = m.get("id") or m.get("name") or m.get("model")
                if name:
                    out.append(str(name))
        return sorted(set(out))
    return []


def catalog_models() -> dict[str, list[str]]:
    """Объединённый список моделей по провайдерам: живой каталог + статический (если живой пуст)."""
    out: dict[str, list[str]] = {}
    for path in (STATIC_CATALOG_PATH, CATALOG_PATH):
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        for pid, pv in ((data.get("providers") or {}).items()):
            names = model_names((pv or {}).get("models"))
            if names:
                out[pid] = sorted(set(out.get(pid, [])) | set(names))
    return out


def default_pool(catalog: dict) -> dict:
    """Начальный снимок: живые провайдеры с моделями — выключены (вкл вручную)."""
    skip = provider_skip_map()
    providers = {}
    for pid, names in sorted(catalog_models().items()):
        if pid in skip or not names:
            continue
        providers[pid] = {
            "enabled": False,
            "models": {mid: {"enabled": False, "priority": 0} for mid in names},
        }
    return {
        "meta": {
            "schema": "key-rotator/pool/1",
            "note": "Ручной выбор владельца: enabled/disabled + порядок приоритета. "
                    "Писатель — tools/key-rotator/pool-ui.py. Выключенное ротатор не использует.",
            "word": "кликабельный список с чекбоксами вкл/откл + порядок (владелец, 07.12.2026)",
        },
        "updated": None,
        "providers": providers,
    }


def load_pool() -> dict:
    if POOL_PATH.is_file():
        try:
            return json.loads(POOL_PATH.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"[pool-ui] pool.json нечитаем ({e}) — использую дефолт")
    catalog = load_catalog() or {}
    return default_pool(catalog)


def save_pool(pool: dict) -> None:
    pool["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    POOL_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = POOL_PATH.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(pool, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(POOL_PATH)


def load_catalog() -> dict | None:
    if not CATALOG_PATH.is_file():
        return None
    try:
        return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    except Exception:
        return None


def provider_skip_map() -> dict[str, str]:
    """Провайдеры вне пула по каталогу providers.json (skip: retired/duplicate/managed/backlog)."""
    path = TOOL_DIR / "providers.json"
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    out: dict[str, str] = {}
    for pid, pv in ((data.get("providers") or {}).items()):
        skip = (pv or {}).get("skip")
        if skip:
            out[pid] = str(skip)
    return out


# ---------------------------------------------------------------- здоровье

def health_snapshot() -> dict:
    """Последняя строка на провайдера из provider-health.jsonl (read-only)."""
    out: dict[str, dict] = {}
    if not HEALTH_PATH.is_file():
        return out
    try:
        with HEALTH_PATH.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except Exception:
                    continue
                pid = row.get("provider_id")
                if pid:
                    out[pid] = {
                        "ts": row.get("ts"),
                        "status": row.get("status"),
                        "warnings": row.get("warnings") or [],
                        "source": row.get("source"),
                    }
    except Exception:
        pass
    return out


# ---------------------------------------------------------------- данные UI

def model_auto_off() -> dict[tuple[str, str], dict]:
    """Нерабочие модели: absent/blocked по admission, инцидентам и model-level health.
    Возвращает {(provider, model): {"reason": str, "at": str}}."""
    out: dict[tuple[str, str], dict] = {}
    # admission.json: absent / blocked
    try:
        adm = json.loads((VAULT_ROOT / "control-plane" / "routing" / "admission.json").read_text(encoding="utf-8"))
        for m in adm.get("models") or []:
            st = (m or {}).get("status")
            if st in ("absent", "blocked"):
                out[(m.get("provider"), m.get("model"))] = {
                    "reason": f"{st}: {(m.get('reason') or '')[:120]}",
                    "at": str(m.get("checked") or ""),
                }
    except Exception:
        pass
    # provider-incidents.jsonl: model-level blocked
    try:
        with INCIDENTS_PATH.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except Exception:
                    continue
                pid, mid = row.get("provider"), row.get("model")
                if not pid or not mid:
                    continue
                st = str(row.get("status") or row.get("severity") or "").lower()
                if st in ("blocked", "absent", "fabrication"):
                    out[(pid, mid)] = {
                        "reason": f"{st}: {(row.get('reason') or row.get('note') or '')[:120]}",
                        "at": str(row.get("ts") or row.get("date") or ""),
                    }
    except Exception:
        pass
    # provider-health.jsonl: model_absent:/model_error:/model_blocked:
    try:
        with HEALTH_PATH.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except Exception:
                    continue
                for w in row.get("warnings") or []:
                    m = re.match(r"model_(absent|error|blocked):([^:]+):(.+)$", str(w))
                    if m:
                        out[(m.group(2), m.group(3))] = {
                            "reason": f"{m.group(1)}: {w}",
                            "at": str(row.get("ts") or ""),
                        }
    except Exception:
        pass
    return out


def build_data() -> dict:
    catalog = load_catalog() or {}
    pool = load_pool()
    health = health_snapshot()
    providers_out = []
    pool_providers = pool.get("providers") or {}
    skip = provider_skip_map()

    for pid, names in sorted(catalog_models().items()):
        if pid in skip or not names:
            continue
        pstate = pool_providers.get(pid) or {}
        mstate = pstate.get("models") or {}
        h = health.get(pid) or {}
        models_out = []
        auto = model_auto_off()
        changed = False
        for mid in names:
            st = mstate.get(mid) or {}
            reason = auto.get((pid, mid))
            if reason:
                override = str(st.get("manual_override_at") or "")
                fact_at = str(reason.get("at") or "")
                # ручное включение сильнее автоотключения, пока не пришёл новый факт
                if override and (not fact_at or override >= fact_at):
                    pass
                else:
                    if st.get("enabled") or not st.get("auto_disabled"):
                        st["enabled"] = False
                        st["auto_disabled"] = reason
                        mstate[mid] = st
                        changed = True
            models_out.append({
                "id": mid,
                "enabled": bool(st.get("enabled", False)),
                "priority": int(st.get("priority", 0) or 0),
                "auto_disabled": st.get("auto_disabled") if not st.get("enabled") else None,
            })
        # модели, которые есть только в пуле (каталог их сейчас не листит) — не теряем выбор
        known = set(names)
        for mid, st in sorted(mstate.items()):
            if mid in known:
                continue
            st = st or {}
            reason = auto.get((pid, mid))
            if reason:
                override = str(st.get("manual_override_at") or "")
                fact_at = str(reason.get("at") or "")
                if not (override and (not fact_at or override >= fact_at)):
                    if st.get("enabled") or not st.get("auto_disabled"):
                        st["enabled"] = False
                        st["auto_disabled"] = reason
                        mstate[mid] = st
                        changed = True
            models_out.append({
                "id": mid,
                "enabled": bool(st.get("enabled", False)),
                "priority": int(st.get("priority", 0) or 0),
                "auto_disabled": st.get("auto_disabled") if not st.get("enabled") else None,
            })
        # порядок: приоритет по убыванию, потом имя
        models_out.sort(key=lambda m: (-m["priority"], m["id"]))
        if changed:
            try:
                save_pool(pool)
            except Exception:
                pass
        providers_out.append({
            "id": pid,
            "enabled": bool(pstate.get("enabled", False)),
            "health": {"status": h.get("status"), "ts": h.get("ts"),
                       "warnings": (h.get("warnings") or [])[:3]},
            "models": models_out,
            "model_count": len(models_out),
        })

    return {
        "catalog_ts": catalog.get("ts"),
        "pool_updated": pool.get("updated"),
        "providers": providers_out,
    }


# ---------------------------------------------------------------- HTTP

class Handler(BaseHTTPRequestHandler):
    server_version = "pool-ui/1"

    def log_message(self, fmt, *args):  # тихий лог
        pass

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            self._send(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
        elif path == "/data":
            data = build_data()
            self._send(200, json.dumps(data, ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")
        else:
            self._send(404, b"not found", "text/plain")

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/update":
            self._send(404, b"not found", "text/plain")
            return
        try:
            n = int(self.headers.get("Content-Length") or 0)
            req = json.loads(self.rfile.read(n).decode("utf-8"))
        except Exception as e:
            self._send(400, json.dumps({"ok": False, "error": str(e)}).encode(),
                       "application/json")
            return

        with _LOCK:
            pool = load_pool()
            providers = pool.setdefault("providers", {})
            for pch in req.get("providers", []):
                pid = pch.get("id")
                if not pid or not isinstance(pid, str):
                    continue
                st = providers.setdefault(pid, {"enabled": False, "models": {}})
                if "enabled" in pch:
                    st["enabled"] = bool(pch["enabled"])
                for mch in pch.get("models", []):
                    mid = mch.get("id")
                    if not mid or not isinstance(mid, str):
                        continue
                    ms = st["models"].setdefault(mid, {"enabled": False, "priority": 0})
                    if "enabled" in mch:
                        ms["enabled"] = bool(mch["enabled"])
                        if ms["enabled"]:
                            ms["manual_override_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                            ms["auto_disabled"] = None
                        else:
                            ms.pop("auto_disabled", None)
                    if "priority" in mch:
                        try:
                            ms["priority"] = int(mch["priority"])
                        except (TypeError, ValueError):
                            pass
            save_pool(pool)
        data = build_data()
        self._send(200, json.dumps({"ok": True, "data": data}, ensure_ascii=False)
                   .encode("utf-8"), "application/json; charset=utf-8")


# ---------------------------------------------------------------- страница

PAGE = """<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<title>Пул моделей — ручной выбор</title>
<style>
 body{font-family:system-ui,sans-serif;margin:0;background:#101418;color:#e6e6e6}
 header{padding:12px 20px;background:#171c22;display:flex;gap:16px;align-items:center;position:sticky;top:0}
 h1{font-size:16px;margin:0}
 .meta{color:#8b98a5;font-size:12px}
 main{display:flex;gap:0;height:calc(100vh - 49px)}
 #providers{width:280px;overflow-y:auto;border-right:1px solid #232b33;background:#131920}
 .prow{padding:10px 14px;border-bottom:1px solid #1d242c;cursor:pointer;display:flex;gap:8px;align-items:center}
 .prow:hover{background:#1a222b}
 .prow.sel{background:#20303f}
 .pname{font-weight:600;font-size:14px}
 .pmeta{margin-left:auto;font-size:11px;color:#8b98a5;text-align:right}
 .st-ACTIVE{color:#4fbf67}.st-DEGRADED{color:#d9a13c}.st-ERROR,.st-BLOCKED{color:#e05252}.st-SKIPPED{color:#8b98a5}
 #models{flex:1;overflow-y:auto;padding:14px 22px}
 .mrow{display:flex;align-items:center;gap:10px;padding:7px 10px;border-bottom:1px solid #1a2027;border-radius:6px}
 .mrow:hover{background:#182028}
 .mrow.off{opacity:.45}
 .mrow .mid{font-size:13px}
 .grip{cursor:grab;color:#55636f;font-size:15px;user-select:none}
 label.ck{display:flex;align-items:center;gap:6px;font-size:12px;color:#aab6c2}
 input[type=checkbox]{width:16px;height:16px;accent-color:#3d8bfd}
 .btn{background:#243040;border:1px solid #31404f;color:#e6e6e6;border-radius:6px;padding:5px 12px;font-size:12px;cursor:pointer}
 .btn:hover{background:#2c3a4c}
 #models h2{font-size:14px;margin:4px 0 10px;color:#c9d4de}
 .hint{font-size:11px;color:#66737f;margin:6px 0 14px}
 .auto{color:#e05252;font-size:11px;max-width:380px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
</style></head><body>
<header>
 <h1>Пул моделей — ручной выбор</h1>
 <span class="meta" id="meta"></span>
 <span style="flex:1"></span>
 <button class="btn" onclick="reload()">Обновить здоровье</button>
</header>
<main>
 <nav id="providers"></nav>
 <section id="models"><div class="hint">Выбери провайдера слева. Чекбокс — вкл/откл; стрелки — порядок приоритета (выше = первый кандидат при failover).</div><div id="mlist"></div></section>
</main>
<script>
let DATA=null, SEL=null;
async function reload(){const r=await fetch('/data');DATA=await r.json();render();}
async function update(payload){const r=await fetch('/update',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});const j=await r.json();if(j.ok){DATA=j.data;render();}else alert('Ошибка сохранения: '+j.error);}
function esc(s){return (s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function render(){
 document.getElementById('meta').textContent='каталог: '+(DATA.catalog_ts||'?')+' · пул обновлён: '+(DATA.pool_updated||'—');
 const nav=document.getElementById('providers');nav.innerHTML='';
 DATA.providers.forEach((p,i)=>{
  const d=document.createElement('div');d.className='prow'+(SEL===i?' sel':'');
  const h=p.health||{};const st=h.status||'?';
  d.innerHTML='<input type="checkbox" '+(p.enabled?'checked':'')+' onchange="toggleProvider('+i+',this.checked)" onclick="event.stopPropagation()">'
   +'<span class="pname">'+esc(p.id)+'</span>'
   +'<span class="pmeta"><span class="st-'+esc(st)+'">'+esc(st)+'</span><br>'+p.model_count+' мод.</span>';
  d.onclick=()=>{SEL=i;render();};
  nav.appendChild(d);});
 if(SEL===null||SEL>=DATA.providers.length)SEL=DATA.providers.findIndex(p=>p.enabled);
 if(SEL<0)SEL=0;
 const p=DATA.providers[SEL];const box=document.getElementById('mlist');
 if(!p){box.innerHTML='';return;}
 box.innerHTML='<h2>'+esc(p.id)+' — модели ('+p.model_count+')</h2>';
 const list=document.createElement('div');
 p.models.forEach((m,j)=>{
  const d=document.createElement('div');d.className='mrow'+(m.enabled?'':' off');
  d.innerHTML='<span class="grip" title="порядок">⠿</span>'
   +'<input type="checkbox" '+(m.enabled?'checked':'')+' onchange="toggleModel('+j+',this.checked)">'
   +'<span class="mid">'+esc(m.id)+'</span><span style="flex:1"></span>'
   +'<span class="meta">приоритет '+m.priority+'</span>'
   +(m.auto_disabled?'<span class="auto" title="'+esc(m.auto_disabled.reason||'')+'">⛔ '+esc((m.auto_disabled.reason||'').slice(0,60))+'</span>':'')
   +'<button class="btn" onclick="move('+j+',-1)">▲</button><button class="btn" onclick="move('+j+',1)">▼</button>';
  list.appendChild(d);});
 box.appendChild(list);
}
function toggleProvider(i,v){const p=DATA.providers[i];update({providers:[{id:p.id,enabled:v}]});}
function toggleModel(j,v){const p=DATA.providers[SEL];update({providers:[{id:p.id,models:[{id:p.models[j].id,enabled:v}]}]});}
function move(j,dir){const p=DATA.providers[SEL];const models=p.models;const k=j+dir;if(k<0||k>=models.length)return;
 // порядок = по убыванию priority: пересчитываем приоритеты новой последовательности включённых
 const ordered=models.slice();const t=ordered[j];ordered[j]=ordered[k];ordered[k]=t;
 const payload={id:p.id,models:[]};let prio=ordered.length;
 ordered.forEach(m=>{payload.models.push({id:m.id,priority:m.enabled?prio--:0});});
 update({providers:[payload]});}
reload();
setInterval(reload, 30000); // автообновление списка
</script></body></html>"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    # первый снимок состояния, если файла ещё нет
    with _LOCK:
        pool = load_pool()
        if not POOL_PATH.is_file():
            save_pool(pool)
            print(f"[pool-ui] создан {POOL_PATH}")

    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{args.port}"
    print(f"[pool-ui] страница: {url}  (Ctrl+C — стоп; состояние: {POOL_PATH})")
    if not args.no_browser:
        threading.Timer(0.6, webbrowser.open, args=(url,)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n[pool-ui] остановлено")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
