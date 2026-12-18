"""Tests for bp_log.py - blood pressure reading logger."""

from bp_log import add_reading, classify, load_readings, make_reading, save_readings, summary


def test_classify_normal():
    assert classify(110, 70) == "Normal"
    assert classify(119, 79) == "Normal"


def test_classify_elevated():
    assert classify(120, 70) == "Elevated"
    assert classify(129, 79) == "Elevated"


def test_classify_stage_1():
    assert classify(130, 70) == "Stage 1"
    assert classify(125, 85) == "Stage 1"
    assert classify(139, 89) == "Stage 1"


def test_classify_stage_2():
    assert classify(140, 80) == "Stage 2"
    assert classify(130, 90) == "Stage 2"


def test_classify_hypertensive_crisis():
    assert classify(180, 100) == "Hypertensive Crisis"
    assert classify(120, 120) == "Hypertensive Crisis"
    assert classify(200, 100) == "Hypertensive Crisis"
    assert classify(200, 130) == "Hypertensive Crisis"


def test_make_reading_sets_category_and_timestamp():
    reading = make_reading(120, 80, 72, "morning")
    assert reading["systolic"] == 120
    assert reading["diastolic"] == 80
    assert reading["pulse"] == 72
    assert reading["notes"] == "morning"
    assert reading["category"] == "Stage 1"
    assert "timestamp" in reading


def test_add_and_load_roundtrip(tmp_path):
    storage = tmp_path / "readings.json"
    add_reading(storage, 120, 80, None, None)
    add_reading(storage, 150, 95, 80, "afternoon")
    readings = load_readings(storage)
    assert len(readings) == 2
    assert readings[0]["category"] == "Stage 1"
    assert readings[1]["category"] == "Stage 2"
    assert readings[1]["notes"] == "afternoon"


def test_storage_creates_parent_directory(tmp_path):
    storage = tmp_path / "nested" / "dir" / "readings.json"
    add_reading(storage, 110, 70, None, None)
    assert storage.exists()
    data = storage.read_text(encoding="utf-8")
    assert "readings" in data


def test_summary_empty():
    report = summary([])
    assert report["count"] == 0


def test_summary_with_readings(tmp_path):
    storage = tmp_path / "readings.json"
    add_reading(storage, 110, 70, None, None)
    add_reading(storage, 150, 95, None, None)
    add_reading(storage, 125, 75, None, None)
    readings = load_readings(storage)
    report = summary(readings)
    assert report["count"] == 3
    assert report["category_counts"]["Normal"] == 1
    assert report["category_counts"]["Stage 2"] == 1
    assert report["category_counts"]["Elevated"] == 1
    assert report["avg_systolic"] == 128.3
    assert report["first"] == readings[0]["timestamp"]
    assert report["last"] == readings[-1]["timestamp"]


def test_save_and_load_preserves_data(tmp_path):
    storage = tmp_path / "readings.json"
    readings = [make_reading(130, 85, 70, "test note")]
    save_readings(storage, readings)
    loaded = load_readings(storage)
    assert loaded == readings
