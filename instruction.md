There is an Apache-style access log at /app/access.log. Parse it and write a summary
report to /app/report.json as a single JSON object with exactly these keys:

1. "total_requests": integer, the total number of log lines (requests) in /app/access.log.
2. "unique_ips": integer, the number of distinct client IP addresses that appear in /app/access.log.
3. "top_path": string, the request path (e.g. "/index.html") that appears most often across all requests, counting every HTTP method.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
