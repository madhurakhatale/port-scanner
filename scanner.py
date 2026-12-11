#!/usr/bin/env python3
"""Multi-threaded TCP port scanner.

ETHICAL USE: Only scan systems you own or have written permission to test.
"""
import argparse
import socket
import time
from concurrent.futures import ThreadPoolExecutor


def scan_port(host: str, port: int, timeout: float):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                try:
                    service = socket.getservbyport(port, "tcp")
                except OSError:
                    service = "unknown"
                return port, service
    except OSError:
        pass
    return None


def parse_ports(spec: str):
    if "-" in spec:
        start, end = spec.split("-")
        return range(int(start), int(end) + 1)
    return [int(p) for p in spec.split(",")]


def main():
    parser = argparse.ArgumentParser(description="Simple multi-threaded TCP port scanner")
    parser.add_argument("host", help="Target host (only scan systems you have permission to test)")
    parser.add_argument("-p", "--ports", default="1-1024", help="e.g. 1-1024 or 22,80,443")
    parser.add_argument("-t", "--threads", type=int, default=100)
    parser.add_argument("--timeout", type=float, default=0.5)
    args = parser.parse_args()

    try:
        ip = socket.gethostbyname(args.host)
    except socket.gaierror:
        raise SystemExit(f"Could not resolve host: {args.host}")

    ports = list(parse_ports(args.ports))
    print(f"Scanning {args.host} ({ip}) | {len(ports)} ports | {args.threads} threads\n")
    start = time.time()
    with ThreadPoolExecutor(max_workers=args.threads) as pool:
        results = [r for r in pool.map(lambda p: scan_port(ip, p, args.timeout), ports) if r]

    print(f"{'PORT':<8}{'STATE':<8}SERVICE")
    for port, service in sorted(results):
        print(f"{port:<8}{'open':<8}{service}")
    if not results:
        print("No open ports found in the scanned range.")
    print(f"\nDone in {time.time() - start:.2f}s")


if __name__ == "__main__":
    main()
