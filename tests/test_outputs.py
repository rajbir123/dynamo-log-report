import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

def _ground_truth():
    import re
    from collections import Counter

    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_report_valid_json():
    """The report file is valid, non-empty JSON."""
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_report_values_correct():
    """The report's computed values match ground truth from the actual log."""
    data = json.loads(REPORT_PATH.read_text())
    total, unique_ips, top_path = _ground_truth()

    assert data.get("total_requests") == total, (
        f"total_requests: expected {total}, got {data.get('total_requests')}"
    )
    assert data.get("unique_ips") == unique_ips, (
        f"unique_ips: expected {unique_ips}, got {data.get('unique_ips')}"
    )
    assert data.get("top_path") == top_path, (
        f"top_path: expected {top_path!r}, got {data.get('top_path')!r}"
    )
