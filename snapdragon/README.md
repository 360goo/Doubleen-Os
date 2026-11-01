# Doubleen OS - Snapdragon edition

Doubleen OS for the HP OmniBook 5 (Snapdragon X, arm64). It boots straight
into a graphical Doubleen desktop written in Python, with its own Linux 7.3
kernel and Python 3.13 built in.

## Files
- `doubleen.py` - the Doubleen desktop/menu (runs at boot)
- `gui.py` - graphics library: windows, buttons, text, shapes, mouse, `ask()`
- `colors.py` - colour names for text programs
- `Doubleen Blocks.html` - Scratch-style block editor that makes `doubleen.py`
  (open it in any browser, works offline)
- `doubleen_init.c` - the boot program: finds the USB stick and starts Doubleen

## Installing on a USB stick (next to Ubuntu)
Download `doubleen-for-ubuntu-stick.zip` from Releases, unzip it onto the stick,
and add this to `boot/grub/grub.cfg`:

    menuentry "Doubleen OS" {
        chainloader /EFI/doubleen/BOOTAA64.EFI
    }

## Updating
Replace `doubleen\doubleen.py` (or `gui.py`) on the stick - no rebuilding needed.
Files your programs save go to `doubleen\data`.
