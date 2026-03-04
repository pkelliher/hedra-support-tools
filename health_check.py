#\!/usr/bin/env python3
"""
health_check.py - Check an API endpoint's health and log response time.
"""

import argparse
import logging
import sys
import time
from datetime import datetime

try:
    import requests
except ImportError:
    sys.exit("Missing dependency: pip install requests")


def setup_logger(log_file: str) -> logging.Logger:
    logger = logging.getLogger("health_check")
    logger.setLevel(logging.INFO)
    fmt = logging.Formatter("%(message)s")

    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(fmt)
    logger.addHandler(stream_handler)

    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    return logger


def check(url: str, timeout: int, logger: logging.Logger) -> bool:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        start = time.perf_counter()
        resp = requests.get(url, timeout=timeout)
        elapsed_ms = int((time.perf_counter() - start) * 1000)
        status = f"{resp.status_code} {resp.reason}"
        logger.info(f"{timestamp} | GET {url} | {status} | {elapsed_ms}ms")
        return resp.ok
    except requests.Timeout:
        logger.info(f"{timestamp} | GET {url} | TIMEOUT after {timeout}s")
        return False
    except requests.ConnectionError as e:
        logger.info(f"{timestamp} | GET {url} | CONNECTION ERROR: {e}")
        return False
    except requests.RequestException as e:
        logger.info(f"{timestamp} | GET {url} | ERROR: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="API health checker")
    parser.add_argument("--url", required=True, help="Endpoint URL to check")
    parser.add_argument("--interval", type=int, default=60, help="Seconds between checks (default: 60)")
    parser.add_argument("--timeout", type=int, default=10, help="Request timeout in seconds (default: 10)")
    parser.add_argument("--runs", type=int, default=1, help="Number of checks (0 = loop forever, default: 1)")
    parser.add_argument("--log", default="health_check.log", help="Log file path (default: health_check.log)")
    args = parser.parse_args()

    logger = setup_logger(args.log)
    logger.info(f"Starting health checks | url={args.url} interval={args.interval}s timeout={args.timeout}s")

    run = 0
    try:
        while True:
            check(args.url, args.timeout, logger)
            run += 1
            if args.runs > 0 and run >= args.runs:
                break
            time.sleep(args.interval)
    except KeyboardInterrupt:
        logger.info("Stopped.")


if __name__ == "__main__":
    main()

