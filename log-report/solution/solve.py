import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_RE = re.compile(r'"\S+\s+(\S+)\s+HTTP/[^\"]+"')


def main() -> None:
    total_requests = 0
    unique_ips: set[str] = set()
    path_counts: Counter[str] = Counter()

    with LOG_PATH.open("r", encoding="utf-8") as log_file:
        for raw_line in log_file:
            line = raw_line.strip()
            if not line:
                continue

            total_requests += 1
            unique_ips.add(line.split(maxsplit=1)[0])

            match = REQUEST_RE.search(line)
            if match is None:
                raise ValueError(f"Could not parse request path from log line: {line}")
            path_counts[match.group(1)] += 1

    if not path_counts:
        raise ValueError("The access log contains no parseable requests")

    highest_count = max(path_counts.values())
    top_path = min(
        path for path, count in path_counts.items() if count == highest_count
    )

    report = {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
