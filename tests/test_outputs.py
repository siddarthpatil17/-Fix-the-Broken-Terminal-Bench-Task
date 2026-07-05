import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """Verify success criterion 1: The output report exists at /app/report.json."""
    assert REPORT_PATH.exists(), f"Expected report at {REPORT_PATH} to exist."


def test_report_is_valid_json():
    """Verify success criterion 2: The output report is a valid JSON document."""
    assert REPORT_PATH.exists(), "Report file does not exist."
    try:
        with open(REPORT_PATH, "r") as f:
            json.load(f)
    except json.JSONDecodeError as e:
        assert False, f"Report is not valid JSON: {e}"


def test_total_requests_correct():
    """Verify success criterion 3: The report contains the key "total_requests" with the correct integer count of all requests in the log file (6)."""
    assert REPORT_PATH.exists(), "Report file does not exist."
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    assert "total_requests" in data, "Key 'total_requests' is missing from report."
    assert (
        data["total_requests"] == 6
    ), f"Expected total_requests to be 6, got {data['total_requests']}."


def test_unique_ips_correct():
    """Verify success criterion 4: The report contains the key "unique_ips" with the correct integer count of unique client IP addresses involved (3)."""
    assert REPORT_PATH.exists(), "Report file does not exist."
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    assert "unique_ips" in data, "Key 'unique_ips' is missing from report."
    assert (
        data["unique_ips"] == 3
    ), f"Expected unique_ips to be 3, got {data['unique_ips']}."


def test_top_path_correct():
    """Verify success criterion 5: The report contains the key "top_path" with the correct string path that was requested the most ("/index.html")."""
    assert REPORT_PATH.exists(), "Report file does not exist."
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    assert "top_path" in data, "Key 'top_path' is missing from report."
    assert (
        data["top_path"] == "/index.html"
    ), f"Expected top_path to be '/index.html', got {data['top_path']}."
