# Doubleen OS

A minimal Linux-based operating system built from scratch, that boots
straight into a custom Python program as its interface.

Built by Rachit (Heyan Ahlawat).

## What it is
- A Linux kernel (6.6) compiled from source
- A BusyBox userspace
- A static Python 3.11 baked in
- Boots directly into `doubleen.py` — a terminal menu OS with a
  Magic 8 Ball, an About screen, and more.

## Files
- `doubleen.py` — the OS program (the interface you see at boot)
- `init` — the first process the kernel runs; launches doubleen.py
- `build-pyos.sh` — build/customization script
- `CUSTOMIZE.md` — how to customize and rebuild

## Building
Requires a Linux environment with `qemu-system-x86`, `cpio`, `gcc`, `make`.
The kernel and initramfs are generated (not stored here). See CUSTOMIZE.md.

## Status
v0.01 — text-based. GUI planned for the future.
