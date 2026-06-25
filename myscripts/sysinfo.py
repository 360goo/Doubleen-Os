#!/usr/bin/env python3
# A tiny system-info tool for PyOS
def read(path):
    try:
        return open(path).read().strip()
    except: return "?"

mem = [l for l in read("/proc/meminfo").splitlines() if "MemTotal" in l or "MemFree" in l]
print("PyOS system info")
print("-" * 30)
print("uptime(s):", read("/proc/uptime").split()[0])
for m in mem: print(m)
