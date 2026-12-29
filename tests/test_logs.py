from pathlib import Path

from log_management.log_analyzer import LogAnalyzer


def test_parse_valid_log_line():
    analyzer = LogAnalyzer()

    line = "2026-12-29 09:00:00 ERROR Database connection failed"

    result = analyzer.parse_log_line(line)

    assert result is not None
    assert result["level"] == "ERROR"
    assert result["message"] == "Database connection failed"


def test_parse_invalid_log_line():
    analyzer = LogAnalyzer()

    result = analyzer.parse_log_line("This is not a valid log")

    assert result is None


def test_analyze_log_file(tmp_path):
    analyzer = LogAnalyzer()

    log_file = tmp_path / "test.log"
    log_file.write_text(
        "2026-12-29 09:00:00 INFO Application started\n"
        "2026-12-29 09:05:00 WARNING High memory usage\n"
        "2026-12-29 09:10:00 ERROR Database failed\n",
        encoding="utf-8"
    )

    result = analyzer.analyze(log_file)

    assert result["summary"]["total_entries"] == 3
    assert result["summary"]["info"] == 1
    assert result["summary"]["warning"] == 1
    assert result["summary"]["error"] == 1


def test_extract_incidents():
    analyzer = LogAnalyzer()

    entries = [
        {
            "timestamp": "2026-12-29T09:00:00",
            "level": "INFO",
            "message": "Application started"
        },
        {
            "timestamp": "2026-12-29T09:05:00",
            "level": "ERROR",
            "message": "Database failed"
        }
    ]

    incidents = analyzer.extract_incidents(entries)

    assert len(incidents) == 1
    assert incidents[0]["severity"] == "ERROR"


def test_missing_log_file():
    analyzer = LogAnalyzer()

    try:
        analyzer.analyze("missing_file.log")
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        pass