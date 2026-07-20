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

def test_criterion_1_file_exists_and_valid_json():
    """instruction.md success criterion 1: The file '/app/report.json' exists and is valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"

def test_criterion_2_total_requests_matches():
    """instruction.md success criterion 2: 'total_requests' matches the actual count of requests in the log."""
    data = json.loads(REPORT_PATH.read_text())
    total, _, _ = _ground_truth()
    assert data.get("total_requests") == total, (
        f"total_requests: expected {total}, got {data.get('total_requests')}"
    )

def test_criterion_3_unique_ips_matches():
    """instruction.md success criterion 3: 'unique_ips' matches the actual count of different IPs in the log."""
    data = json.loads(REPORT_PATH.read_text())
    _, unique_ips, _ = _ground_truth()
    assert data.get("unique_ips") == unique_ips, (
        f"unique_ips: expected {unique_ips}, got {data.get('unique_ips')}"
    )

def test_criterion_4_top_path_matches():
    """instruction.md success criterion 4: 'top_path' matches the path that appears most in the log."""
    data = json.loads(REPORT_PATH.read_text())
    _, _, top_path = _ground_truth()
    assert data.get("top_path") == top_path, (
        f"top_path: expected {top_path!r}, got {data.get('top_path')!r}"
    )
