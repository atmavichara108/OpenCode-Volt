#!/bin/bash
# Pre-commit hook: git-гигиена параллельной работы + пустые файлы + битые викилинки.
# Установка: ln -sf ../../05-Templates/pre-commit-check.sh .git/hooks/pre-commit
#
# Гейты (по порядку):
#   1. Блок коммита напрямую на main/master (кроме merge и явного ALLOW_MAIN=1).
#      Не даёт агентам оставлять работу кучей в канонической ветке — коммиты
#      должны идти в task/feat-ветку, а в main попадать только через merge/release.
#   2. Блок merge-conflict-маркеров (<<<<<<< / ======= / >>>>>>>) в staged-файлах.
#   3. Блок пустых .md-файлов в контент-директориях.
#   4. Блок битых [[wikilink]].
#   8. Блок отставшей шапки памяти: тело изменено, `timestamp:` — нет
#      (04-Memory/*.md; инструмент dotfiles tools/memory/header-check.py).
#
# Переменные окружения:
#   ALLOW_MAIN=1 — разрешить коммит прямо в main (release-флоу, осознанный шаг).
#   MEMORY_HEADER_OK=1 — обойти гейт 8 (только с причиной в сообщении коммита).

set -u

# --- Общие утилиты -----------------------------------------------------------

die() {
  echo "❌ $*" >&2
  exit 1
}

git_branch() {
  git symbolic-ref --short -q HEAD 2>/dev/null || echo "(detached)"
}

is_merge() {
  git rev-parse -q --verify MERGE_HEAD >/dev/null 2>&1
}

staged_files() {
  # Относительные пути staged-файлов (A/M/C/D), по одному на строку.
  git diff --cached --name-only --diff-filter=ACMR
}

# --- Гейт 1: не коммитить напрямую в main/master -----------------------------

echo "🔍 Pre-commit check: ветка..."

branch="$(git_branch)"
case "$branch" in
  main|master)
    if [ "${ALLOW_MAIN:-0}" = "1" ]; then
      echo "ℹ️  Коммит в $branch разрешён явно (ALLOW_MAIN=1)."
    elif is_merge; then
      echo "ℹ️  Коммит в $branch — это merge (MERGE_HEAD), пропускаю." 
    else
      die "запрещён прямой коммит в '$branch'. Создай task-ветку (git switch -c task/<slug>) и коммить туда; в main — только через merge. Форс-обход: ALLOW_MAIN=1."
    fi
    ;;
  *)
    echo "✅ Ветка '$branch' — не main/master, ок."
    ;;
esac

# --- Гейт 2: конфликт-маркеры в staged-файлах ---------------------------------

echo "🔍 Pre-commit check: merge-conflict маркеры..."

bad_markers=false
while IFS= read -r f; do
  [ -z "$f" ] && continue
  cache="$f"
  if git show ":$cache" 2>/dev/null | grep -Eq '^(<{7}[[:space:]]|>{7}[[:space:]]|={7}$)'; then
    echo "❌ Конфликт-маркеры в staged-файле: $f"
    bad_markers=true
  fi
done < <(staged_files)
if $bad_markers; then
  die "Найден незавершённый merge-conflict. Разреши конфликт и пере-stage файлы."
fi
echo "✅ Конфликт-маркеров нет"

# --- Гейт 3: пустые .md-файлы ------------------------------------------------

echo "🔍 Pre-commit check: пустые файлы..."

EMPTY_FILES=$(find 02-Methods 05-Templates -name "*.md" -empty 2>/dev/null)
if [ -n "$EMPTY_FILES" ]; then
  echo "❌ Найдены пустые файлы:"
  echo "$EMPTY_FILES"
  exit 1
fi
echo "✅ Пустых файлов нет"

# --- Гейт 4: битые [[wikilink]] ----------------------------------------------

echo "🔍 Pre-commit check: битые [[wikilink]]..."

while read -r target; do
  [[ "$target" == "..." ]] && continue
  [[ "$target" == *"#"* ]] && continue  # anchor-ссылка
  target="${target%\\}"                 # отрезать \ перед | в таблицах
  found=false
  for ext in "" ".md" ".json" ".jsonc" ".js" ".sh"; do
    [ -f "$target$ext" ] && { found=true; break; }
  done
  if ! $found; then
    for dir in "" "01-Reference/" "02-Methods/" "03-Projects/" "04-Memory/" ".opencode/agent/" ".opencode/command/"; do
      for ext in "" ".md" ".json" ".jsonc" ".sh"; do
        [ -f "${dir}${target}${ext}" ] && { found=true; break 2; }
      done
    done
  fi
  if ! $found; then
    echo "❌ Битый викилинк: [[$target]]"
    exit 1
  fi
done < <(git diff --cached --name-only --diff-filter=ACMR | grep -E '\.md$' | while IFS= read -r f; do
  # Known-FP fix v2: вырезаем fenced code-блоки и inline-code — иначе
  # mermaid-узлы [[...]] и bash [[ ]] в код-примерах дают ложные битые линки.
  git show ":$f" 2>/dev/null | awk '/^```/{c=!c;next} !c' | sed 's/`[^`]*`//g'
done | rg -o '\[\[([^\]|]+)' --no-filename --no-line-number 2>/dev/null | sed 's/\[\[//' | sort -u)

echo "✅ Все викилинки валидны"

# --- Гейт 5: frontmatter — валидность YAML + полнота полей (объединённый, ЦУ одобрила 2026-10-22)
# Под-проверка (а): YAML-валидность — fm.py lint (инструмент dotfiles tools/vault-frontmatter/)
# Под-проверка (б): полнота полей type/title/timestamp для новых .md в контент-директориях.
# Канон полей — 05-Templates/*.md. Отсутствие = red commit. Обход: FRONTMATTER_OK=1.

FRONTMATTER_DIRS="06-Audits/ 02-Methods/ 10-Deck/ 01-Policies/"
FRONTMATTER_FIELDS="type title timestamp"
FM_LINT="${FM_LINT:-$HOME/dotfiles/tools/vault-frontmatter/fm.py}"

if [ "${FRONTMATTER_OK:-0}" != "1" ]; then
  # Под-проверка (а): YAML-валидность всех staged .md (не только новых)
  for f in $(git diff --cached --name-only --diff-filter=ACM | grep '\.md$'); do
    [ -f "$f" ] || continue
    if python3 "$FM_LINT" check "$f" 2>&1 | grep -q 'FAIL\|бит\|error'; then
      die "Гейт 5(а): $f — невалидный YAML во frontmatter. Обход: FRONTMATTER_OK=1"
    fi
  done
  # Под-проверка (б): полнота полей для НОВЫХ .md в контент-директориях
  for f in $(git diff --cached --name-only --diff-filter=A); do
    case "$f" in
      *.md) ;;
      *) continue ;;
    esac
    matched=""
    for d in $FRONTMATTER_DIRS; do
      case "$f" in
        "$d"*) matched=1; break ;;
      esac
    done
    [ -z "$matched" ] && continue
    [ -f "$f" ] || continue
    head -1 "$f" | grep -q '^---' || {
      die "Гейт 5: $f — нет frontmatter (--- в первой строке). Обход: FRONTMATTER_OK=1"
    }
    for field in $FRONTMATTER_FIELDS; do
      if ! sed -n '/^---$/,/^---$/p' "$f" | head -20 | grep -q "^${field}:"; then
        die "Гейт 5: $f — обязательное поле '${field}' отсутствует. Обход: FRONTMATTER_OK=1"
      fi
    done
  done
fi

# --- Гейт 6: decode-мусор (garbage-guard, ratified Рудрой 2026-10-07) --------
# Детектор zero-LLM живёт в dotfiles-ядре; vault вызывает его как хост-инструмент.
# Обход: GARBAGE_OK=1 (как MOJIBAKE_OK в dotfiles-гейте 6).

if [[ "${GARBAGE_OK:-}" != "1" ]]; then
  GG="${GARBAGE_GUARD:-$HOME/dotfiles/tools/garbage-guard/guard.py}"
  if [ -f "$GG" ]; then
    echo "🔍 Pre-commit check: decode-мусор (garbage-guard)..."
    # scan --staged привязан к REPO детектора (dotfiles), поэтому контент
    # проверяем через check-text (stdin) — кросс-репозиторно без правки ядра.
    bad=0
    while read -r f; do
      case "$f" in *.md|*.jsonl|*.json|*.jsonc|*.txt) ;; *) continue ;; esac
      if ! git show ":$f" 2>/dev/null | python3 "$GG" check-text 2>/dev/null; then
        echo "❌ Decode-мусор: $f"
        bad=1
      fi
    done < <(git diff --cached --name-only --diff-filter=ACM)
    if [ "$bad" -eq 1 ]; then
      echo "❌ Decode-мусор в staged. Обход: GARBAGE_OK=1 git commit (только whitelist-доказанные вхождения)"
      exit 1
    fi
    echo "✅ Decode-мусора нет"
  fi
fi

# 6. model-watch: снапшот каталога моделей должен быть свежее 7 дней (T-178)
if [ -z "${MODEL_OK:-}" ] && [ -f "$HOME/dotfiles/tools/model-watch/gate-check.py" ]; then
  echo "🔍 Pre-commit check: свежесть каталога моделей..."
  # pipefail нужен, чтобы exit-code gate-check не терялся в пайпе; иначе FAIL глотается
  set -o pipefail
  if ! python3 "$HOME/dotfiles/tools/model-watch/gate-check.py" 2>&1; then
    echo "⚠️  model-watch FAILED: обход MODEL_OK=1 с обоснованием (например: оффлайн-сессия)"
    exit 1
  fi
  set +o pipefail
else
  echo "🔍 Pre-commit check: свежесть каталога моделей... пропущен"
fi

# --- Гейт 8: шапка файла памяти не отстаёт от тела (ЦУ 09.12.2026) ----------
# Тело обновили, `timestamp:` в шапке — нет: для отбора по свежести документ врёт.
# Инструмент: dotfiles tools/memory/header-check.py (--staged, --fix --staged).
# Обход: MEMORY_HEADER_OK=1 — только с причиной в сообщении коммита.
# Ложные срабатывания на чужой ветке НЕ отключаем: сообщаем число ЦУ (решение ЦУ 09.12).

HC="${HEADER_CHECK:-$HOME/dotfiles/tools/memory/header-check.py}"
if [ "${MEMORY_HEADER_OK:-0}" != "1" ] && [ -f "$HC" ]; then
  echo "🔍 Pre-commit check: шапки памяти..."
  if ! python3 "$HC" --staged --repo "$(git rev-parse --show-toplevel)" --strict; then
    echo "❌ Гейт 8: шапка памяти отстала от тела. Команда исправления — строкой выше"
    echo "   (подтягивает только timestamp, смысл описания не трогает). Обход: MEMORY_HEADER_OK=1"
    exit 1
  fi
  echo "✅ Шапки памяти согласованы с телом"
fi

echo "🎉 Все pre-commit гейты пройдены"
exit 0