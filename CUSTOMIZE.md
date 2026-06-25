# Customizing PyOS — your easy workflow

You now have a one-command tool to change PyOS and reboot it: **`build-pyos.sh`**.

## Folder layout (put all these in `~/pyos`)
```
~/pyos/
  bzImage              <- the kernel (don't need to touch)
  initramfs.cpio.gz    <- the userspace (rebuilt for you automatically)
  build-pyos.sh        <- YOUR TOOL: rebuild + boot
  myscripts/           <- drop your .py / .sh files here, they appear in /root
      hello.py
      sysinfo.py
```

## First-time setup (do this once)
Add Python to PyOS and boot:
```
cd ~/pyos
chmod +x build-pyos.sh
./build-pyos.sh --python
```
This downloads a static Python, bakes it in, rebuilds, and boots. Inside PyOS, try:
```
python /root/hello.py
python
```

## Everyday customizing (the loop you'll use)
1. Edit the banner / startup: open `build-pyos.sh`, find the `Welcome to PyOS` lines (section 4), change the text.
2. Add a program: drop any `hello2.py` into `myscripts/`.
3. Rebuild + boot:
   ```
   ./build-pyos.sh
   ```
   (Python is already baked in from the first run, so you don't need `--python` again.)

That's the whole loop: **edit → `./build-pyos.sh` → see it in PyOS.** Takes a few seconds.

## Useful flags
- `./build-pyos.sh`          rebuild + boot
- `./build-pyos.sh --build`  rebuild only (don't boot) — handy if you just want the file
- `./build-pyos.sh --python` re-download Python (only needed once, or to upgrade)

## Inside PyOS
- Exit QEMU: press **Ctrl-A**, release, then **X**
- Run a script: `python /root/hello.py`
- Interactive Python: just type `python`
- See your files: `ls /root`
- Edit a file live (inside PyOS): `vi /root/test.py`

## Ideas to try next
- Make a Python script your **default shell** (replace the `setsid cttyhack /bin/sh` line in init with your own Python menu program) — turns PyOS into a Python-driven OS.
- Add more BusyBox features, networking (kernel needs `CONFIG_NET` + e1000), or a writable disk.
- Theme the banner with ASCII art.

Have fun — this is genuinely your OS now.
