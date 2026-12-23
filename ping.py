#!/usr/bin/env python3
import csv, ipaddress, platform, subprocess, sys, time
from datetime import datetime

if len(sys.argv) < 2:
    sys.exit("Uso: ping.py <ip> [ip...]")
flag = "-n" if platform.system() == "Windows" else "-c"
with open("ping_log.csv", "a", newline="") as f:
    log = csv.writer(f)
    for host in sys.argv[1:]:
        try:
            ipaddress.ip_address(host)
        except ValueError:
            print(f"{host}: IP inválida")
            continue
        start = time.perf_counter()
        try:
            r = subprocess.run(["ping", flag, "1", host], capture_output=True, timeout=5)
            up = r.returncode == 0 and (":" in host or b"ttl=" in r.stdout.lower())
        except subprocess.TimeoutExpired:
            up = False
        ms = f"{(time.perf_counter() - start) * 1000:.1f}" if up else ""
        state = "ACTIVO" if up else "SIN RESPUESTA"
        log.writerow([datetime.now().isoformat(timespec="seconds"), host, state, ms])
        print(f"{host:<20} {state} {ms + ' ms (aprox.)' if up else ''}")
