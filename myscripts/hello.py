#!/usr/bin/env python3
# Your first program running INSIDE PyOS!
import platform, os

print("=" * 40)
print("  Hello from Python, running inside PyOS!")
print("=" * 40)
print(f"  Python : {platform.python_version()}")
print(f"  Kernel : {platform.release()}")
print(f"  Files in /root: {os.listdir('/root')}")
print("=" * 40)
print("  Edit me at: myscripts/hello.py on your PC,")
print("  then re-run ./build-pyos.sh to see changes.")
