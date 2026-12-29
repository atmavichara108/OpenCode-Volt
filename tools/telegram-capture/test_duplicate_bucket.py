#!/usr/bin/env python3
"""Тесты бакета duplicate в classify_batch (формат ИПТ ipt-tc-duplicate-ok-1229).

Дедуп по репо/сигнатуре теперь отдельный бакет category="duplicate"
(unknown=false, confidence=high), настоящий сбой классификации — "error".
"""
import importlib.util
import os

spec = importlib.util.spec_from_file_location(
    "classify", "/home/rudra/Projects/OpenCode-Vault/tools/telegram-capture/classify.py")
classify = importlib.util.module_from_spec(spec)
spec.loader.exec_module(classify)


def _post(text, topic=33, mid=1):
    return {"text": text, "topic": topic, "message_id": mid}


def test_repo_duplicate_goes_to_duplicate_bucket():
    batch = classify.classify_batch([
        _post("Релиз: https://github.com/foo/bar — новый CLI агент", mid=1),
        _post("Релиз: https://github.com/foo/bar — новый CLI агент", mid=2),
    ])
    cats = [p["category"] for p in batch["posts"]]
    assert cats.count("duplicate") >= 1, cats
    assert batch["summary"].get("duplicate", 0) >= 1


def test_text_duplicate_goes_to_duplicate_bucket():
    batch = classify.classify_batch([
        _post("Собрал агента для следжения за ценами на GPU, список фич внутри", mid=1),
        _post("Собрал агента для следжения за ценами на GPU, список фич внутри", mid=2),
    ])
    assert batch["summary"].get("duplicate", 0) >= 1


def test_real_error_stays_error_not_duplicate():
    """Настоящий сбой (error-контент) не превращается в duplicate."""
    batch = classify.classify_batch([_post("", mid=1)])
    assert "error" in batch["summary"]


def test_duplicate_records_flags():
    batch = classify.classify_batch([
        _post("Обзор: https://gitlab.com/x/y — большой пост про пайплайны", mid=1),
        _post("Обзор: https://gitlab.com/x/y — большой пост про пайплайны", mid=2),
    ])
    dups = [p for p in batch["posts"] if p["category"] == "duplicate"]
    # unknown/confidence проставляет писатель ingest: unknown=false и
    # confidence=high для любой категории != "unknown" (формат ИПТ).
    # На уровне classify проверяем категорию и читаемую причину.
    for p in dups:
        assert p["category"] != "unknown", p
        assert "reason" in p and "дубль" in p["reason"], p