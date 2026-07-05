Analyze the Apache-style access log file located at `/app/access.log` and generate a JSON summary report.

The task will be verified based on the following success criteria:
1. The output report exists at `/app/report.json`.
2. The output report is a valid JSON document.
3. The report contains the key `"total_requests"` with the correct integer count of all requests in the log file.
4. The report contains the key `"unique_ips"` with the correct integer count of unique client IP addresses involved.
5. The report contains the key `"top_path"` with the correct string path that was requested the most.
