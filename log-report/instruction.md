# Access-log report

Analyze the Apache-style access log at `/app/access.log` and create a summary report at `/app/report.json`.

## Success criteria

1. Read every non-empty log line as one request.
2. Count distinct client IP addresses using the first whitespace-delimited field of each request line.
3. Count request paths using the path in the quoted HTTP request, across all HTTP methods. If multiple paths have the same highest count, choose the lexicographically smallest path.
4. Write `/app/report.json` as a valid JSON object containing exactly these fields:
   - `total_requests`: integer number of non-empty request lines
   - `unique_ips`: integer number of distinct client IP addresses
   - `top_path`: string containing the most frequently requested path
5. Do not include additional keys in the JSON object.
