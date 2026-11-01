# Made with Doubleen Blocks
from gui import *
import time, random, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # lets 'import' find your own .py files

_buttons = {}
_windows = {}
_ui = {"answer": ""}
click_x = click_y = 0
key_name = ""

def _file_path(name):
    return os.path.join("/data", name) if os.path.isdir("/data") else name

def _save_file(name, text, mode="w"):
    with open(_file_path(name), mode) as f:
        f.write(str(text))

def _read_file(name):
    try:
        with open(_file_path(name)) as f:
            return f.read()
    except OSError:
        return ""

def _picture(x, y, name):
    try:
        image(x, y, name)
    except (OSError, ValueError) as e:
        text(x, y, "[" + name + ": " + str(e)[:30] + "]", RED)

Answer = None
My_Notes = None
clicks = None
Notes_name = None

def when_1():
    global clicks, My_Notes, Answer, Notes_name
    clear((0, 0, 153))
    rect(0, 0, WIDTH, 32, (40, 90, 215))
    text(10, 8, str(' Welcome to Doubleen OS'), WHITE)
    clicks = 0
    _windows["Welcome"] = window(120, 100, 420, 240, "Welcome")
    text(140, 150, str('Hello from Heyan Ahlawat!'), (0, 0, 0), size=1)
    circle(400, 240, 40, (245, 140, 30))
    _buttons["Continue"] = button(140, 270, "Continue")

def when_2():
    global clicks, My_Notes, Answer, Notes_name
    Answer = ''
    My_Notes = ''
    Notes_name = ''
    _ui["answer"] = ask(str('Do you want to use Notes '))
    Answer = _ui["answer"]
    if Answer == 'yes':
      _ui["answer"] = ask(str('What do you want to type?'))
      My_Notes = _ui["answer"]
      _ui["answer"] = ask(str('Type the name of the file...'))
      Notes_name = _ui["answer"]
      _save_file(Notes_name, My_Notes)
    else:
      pass

def when_3():
    global clicks, My_Notes, Answer, Notes_name
    show()
    raise SystemExit

def when_4():
    global clicks, My_Notes, Answer, Notes_name
    show()
    raise SystemExit


def run():
    global click_x, click_y, key_name
    when_1()
    show()
    while True:
        ev = wait()
        if ev.kind == "click":
            click_x, click_y = ev.x, ev.y
            handled = False
            if "Continue" in _buttons and _buttons["Continue"].clicked(ev):
                when_2(); handled = True
            if "Welcome" in _windows and _windows["Welcome"].clicked(ev):
                when_4(); handled = True
        elif ev.kind == "key":
            key_name = ev.key
            if ev.key == "q":
                when_3()
        show()

try:
    run()
except SystemExit:
    pass
