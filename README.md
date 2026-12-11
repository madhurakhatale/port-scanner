# 🔎 Python Port Scanner

A fast, multi-threaded TCP port scanner written in Python using only the standard library. Built to understand how network reconnaissance and sockets work.

> ⚠️ **Ethical use only.** Scan only systems you own or have explicit written permission to test. Unauthorised scanning may be illegal.

## Features
- Scan a range (`1-1024`) or specific ports (`22,80,443`)
- Multi-threaded for speed, with a configurable thread count
- Identifies common services by port number
- Adjustable timeout
- No external dependencies

## Tech Stack
`Python` `socket` `concurrent.futures`

## Usage
```bash
git clone https://github.com/madhurakhatale/port-scanner.git
cd port-scanner

python scanner.py 127.0.0.1
python scanner.py 127.0.0.1 -p 20-100
python scanner.py scanme.nmap.org -p 22,80,443   # Nmap allows scanning this host
```

## Example Output
```
Scanning 127.0.0.1 (127.0.0.1) | 1024 ports | 100 threads

PORT    STATE   SERVICE
22      open    ssh
80      open    http

Done in 1.84s
```

## What I Learned
- TCP connection handling with sockets
- Concurrency with thread pools
- Basics of network reconnaissance used in security assessments

## Future Improvements
- Banner grabbing and service version detection
- UDP scanning
- Export results to JSON/CSV
