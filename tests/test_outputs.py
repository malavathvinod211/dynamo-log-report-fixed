import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists_and_is_valid_json():
    """Prerequisite: the agent must produce /app/report.json as valid JSON."""
    data = _load_report()
    assert isinstance(data, dict)


def test_criterion_1_total_requests():
    """Criterion 1: total_requests equals the number of log lines in /app/access.log (6)."""
    data = _load_report()
    assert data.get("total_requests") == 6


def test_criterion_2_unique_ips():
    """Criterion 2: unique_ips equals the number of distinct client IPs in /app/access.log (3)."""
    data = _load_report()
    assert data.get("unique_ips") == 3


def test_criterion_3_top_path():
    """Criterion 3: top_path is the most-requested path across all methods ('/index.html')."""
    data = _load_report()
    assert data.get("top_path") == "/index.html"
