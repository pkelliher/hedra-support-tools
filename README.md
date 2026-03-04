# hedra-support-tools

Support tools for monitoring and diagnosing API endpoints.

## Tools

### `health_check.py`

Checks an API endpoint's health and logs the response time.

**Usage:**

```bash
python health_check.py --url https://api.example.com/health
```

**Options:**

| Flag | Default | Description |
|---|---|---|
| `--url` | *(required)* | Endpoint URL to check |
| `--interval` | `60` | Seconds between checks |
| `--timeout` | `10` | Request timeout in seconds |
| `--runs` | `1` | Number of checks to run (0 = loop forever) |
| `--log` | `health_check.log` | Log file path |

**Output:**

Logs are written to both stdout and the log file in this format:

```
2026-03-04 12:00:00 | GET https://api.example.com/health | 200 OK | 142ms
2026-03-04 12:01:00 | GET https://api.example.com/health | TIMEOUT after 10s
```

## Requirements

- Python 3.7+
- `requests` library: `pip install requests`

