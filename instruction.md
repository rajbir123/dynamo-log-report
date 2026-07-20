
There is an access log at '/app/access.log' in the working directory. Parse it and produce a JSON summary report.

Save the report to '/app/report.json' with these fields:

1. 'total_requests' - how many requests are in the log (whole number).
2. 'unique_ips' - how many different IP addresses made requests (whole number).
3. 'top_path' - which request path appears most often (text,like '/index.html').

Success criteria:
1. The file '/app/report.json' exists and is valid JSON.
2. 'total_requests' matches the actual count of requests in the log.
3. 'unique_ips' matches the actual count of different IPs in the log.
4. 'top_path' matches the path that appears most in the log.