#!/usr/bin/env python3
"""Тесты suspend-коррекции health (ИПТ ipt-tc-suspend-1228).

После сна машины настенный возраст ингеста/heartbeat читается как застой
(814 мин при 13,5 ч сна) — разовый false-degraded. Коррекция: если после
маркера метрики был suspend — возраст считается от пробуждения.
"""
import importlib.util
import time
from datetime import datetime, timedelta, timezone
from unittest import mock

spec = importlib.util.spec_from_file_location(
    "ingest", "/home/rudra/Projects/OpenCode-Vault/tools/telegram-capture/ingest.py")
ingest = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ingest)

NOW = datetime.now(timezone.utc)
NOW_E = NOW.timestamp()


def test_no_wake_unchanged():
    """Сна после маркера не было — возраст как есть."""
    with mock.patch.object(ingest, "_awake_since_floor", return_value=None):
        age, wake = ingest.awake_corrected_age(814.0, "2026-12-27T17:00:00+00:00",
                                               NOW_E)
    assert age == 814.0 and wake is None


def test_wake_after_marker_corrects_age():
    """Маркер до сна, пробуждение позже — возраст считается от пробуждения."""
    wake = NOW_E - 300  # проснулись 5 минут назад
    with mock.patch.object(ingest, "_awake_since_floor", return_value=wake):
        age, w = ingest.awake_corrected_age(814.0, "2026-12-27T17:00:00+00:00",
                                            NOW_E)
    assert wake is not None
    assert abs(age - 5.0) < 0.1, age


def test_marker_after_wake_unchanged():
    """Метрика свежее пробуждения — коррекция не искажает."""
    wake = NOW_E - 3600
    with mock.patch.object(ingest, "_awake_since_floor", return_value=wake):
        age, w = ingest.awake_corrected_age(2.0, NOW.isoformat(), NOW_E)
    assert age == 2.0 and wake is not None


def test_none_marker_no_correction():
    """Нет маркера — нет коррекции (None остаётся None)."""
    with mock.patch.object(ingest, "_awake_since_floor", return_value=None):
        age, wake = ingest.awake_corrected_age(None, None, NOW_E)
    assert age is None and wake is None


def test_iso_epoch():
    assert ingest._iso_epoch("2026-12-28T06:39:14+00:00") is not None
    assert ingest._iso_epoch("") is None
    assert ingest._iso_epoch("мусор") is None
    assert ingest._iso_epoch(None) is None


def test_evaluate_health_after_wake_is_ok():
    """Кейс ИПТ: ingest_age после коррекции мал → статус ok, причин нет."""
    wake_age = NOW_E - 300
    with mock.patch.object(ingest, "_awake_since_floor", return_value=wake_age):
        age, _ = ingest.awake_corrected_age(814.0, "2026-12-27T17:00:00+00:00",
                                            NOW_E)
    status, reasons = ingest.evaluate_health("active", 0.7, age, 105)
    assert status == "ok", reasons
    assert reasons == []