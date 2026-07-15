import json
from pathlib import Path
from typing import Any

REPORT_PATH = Path("/app/report.json")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}
EXPECTED_KEYS = set(EXPECTED_REPORT)


def reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_report() -> dict[str, Any]:
    assert REPORT_PATH.is_file(), f"missing output file: {REPORT_PATH}"

    try:
        report = json.loads(
            REPORT_PATH.read_text(encoding="utf-8"),
            object_pairs_hook=reject_duplicate_keys,
        )
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise AssertionError(f"report.json is not valid unambiguous JSON: {exc}") from exc

    assert type(report) is dict, "report.json must contain a JSON object"
    return report


def assert_exact_schema(report: dict[str, Any]) -> None:
    assert set(report) == EXPECTED_KEYS, (
        f"report.json must contain exactly {sorted(EXPECTED_KEYS)}; "
        f"found {sorted(report)}"
    )


def test_report_has_exact_schema() -> None:
    assert_exact_schema(load_report())


def test_report_has_correct_types() -> None:
    report = load_report()
    assert_exact_schema(report)
    assert type(report["total_requests"]) is int, "total_requests must be an integer"
    assert type(report["unique_ips"]) is int, "unique_ips must be an integer"
    assert type(report["top_path"]) is str, "top_path must be a string"


def test_report_has_correct_values() -> None:
    report = load_report()
    assert_exact_schema(report)
    assert report == EXPECTED_REPORT, (
        f"incorrect report contents: expected {EXPECTED_REPORT}, found {report}"
    )
