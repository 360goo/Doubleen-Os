#!/bin/bash
# ============================================================
#  build-pyos.sh — your PyOS customization & rebuild tool
#  Run this in WSL whenever you want to change PyOS and reboot.
#
#  Usage:
#     ./build-pyos.sh          # rebuild initramfs + boot
#     ./build-pyos.sh --python # also download & bake in Python (first time)
#     ./build-pyos.sh --build  # rebuild only, don't boot
# ============================================================

set -e
cd "$(dirname "$0")"          # work from the folder this script lives in
ROOT="$PWD"
RFS="$ROOT/rootfs"           # the editable root filesystem
mkdir -p "$RFS"

# ----- 1. Make sure we have a base rootfs (busybox + dirs) -----
if [ ! -f "$RFS/bin/busybox" ]; then
  echo ">> First run: unpacking the existing initramfs into an editable rootfs..."
  ( cd "$RFS" && zcat "$ROOT/initramfs.cpio.gz" | cpio -idmv ) >/dev/null 2>&1
  echo ">> rootfs ready at $RFS"
fi

# ----- 2. (Optional) download & install static Python -----
if [ "$1" = "--python" ]; then
  echo ">> Downloading static Python (one-time, ~25 MB)..."
  PYURL="https://github.com/astral-sh/python-build-standalone/releases/download/20241016/cpython-3.11.10+20241016-x86_64-unknown-linux-musl-install_only.tar.gz"
  wget -q "$PYURL" -O /tmp/python-static.tar.gz
  echo ">> Extracting Python into the rootfs..."
  mkdir -p "$RFS/opt"
  tar xzf /tmp/python-static.tar.gz -C "$RFS/opt"     # creates /opt/python/
  # make a handy symlink so you can just type 'python' inside PyOS
  ln -sf /opt/python/bin/python3 "$RFS/bin/python"
  ln -sf /opt/python/bin/python3 "$RFS/bin/python3"
  echo ">> Python installed. You can run 'python' inside PyOS."
fi

# ----- 3. Your custom scripts get copied in -----
#  Put any .py or .sh files in a folder called 'myscripts' next to this
#  script, and they'll appear in /root inside PyOS.
if [ -d "$ROOT/myscripts" ]; then
  echo ">> Copying your scripts from myscripts/ into /root ..."
  cp -r "$ROOT/myscripts/." "$RFS/root/"
fi

# ----- 4. Write the init script (edit the banner here!) -----
cat > "$RFS/init" <<'INIT'
#!/bin/sh
mount -t proc  none /proc
mount -t sysfs none /sys
mount -t devtmpfs none /dev 2>/dev/null
hostname pyos
export PATH=/bin:/sbin:/opt/python/bin
clear
echo ""
echo "  ====================================="
echo "    Welcome to PyOS  v0.2  (now with Python!)"
echo "    Built and customized by Rachit"
echo "  ====================================="
echo ""
echo "  Kernel : $(uname -r)"
echo "  Memory : $(grep MemTotal /proc/meminfo | awk '{print $2/1024 " MB"}')"
if [ -x /bin/python ]; then
  echo "  Python : $(/bin/python --version 2>&1)"
fi
echo ""
echo "  Try: python   |   ls /root   |   help"
echo ""
setsid cttyhack /bin/sh
exec /bin/sh
INIT
chmod +x "$RFS/init"

# ----- 5. Repackage the initramfs -----
echo ">> Repackaging initramfs..."
( cd "$RFS" && find . | cpio -o -H newc 2>/dev/null | gzip > "$ROOT/initramfs.cpio.gz" )
echo ">> Done. New initramfs size: $(du -h "$ROOT/initramfs.cpio.gz" | cut -f1)"

# ----- 6. Boot it (unless --build) -----
if [ "$1" != "--build" ]; then
  echo ">> Booting PyOS. (Exit QEMU with: Ctrl-A then X)"
  echo ""
  qemu-system-x86_64 -kernel bzImage -initrd initramfs.cpio.gz \
    -append "console=ttyS0" -nographic -no-reboot -m 256M
fi
