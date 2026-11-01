"""Doubleen OS GUI - simple graphics for Python.

    from gui import *

    clear(DARK_BLUE)
    window(100, 80, 400, 250, "Notes")
    text(120, 130, "Hello from Doubleen!")
    ok = button(120, 200, "OK")
    show()                      # put everything on the screen

    while True:
        ev = wait()             # wait for a click or a key
        if ok.clicked(ev):
            break
        if ev.key == "q":
            break

Colours are (red, green, blue) from 0 to 255, e.g. (255, 128, 0) is orange.
Nothing appears until you call show().
On a phone/PC (no Doubleen screen) show() saves screen.png instead, so you
can still see what you drew.
"""
import os, struct, atexit, time

# ---------------------------------------------------------------- colours
BLACK      = (0, 0, 0)
WHITE      = (255, 255, 255)
GREY       = (128, 128, 128)
LIGHT_GREY = (200, 200, 200)
DARK_GREY  = (60, 60, 60)
RED        = (220, 50, 50)
GREEN      = (40, 170, 70)
BLUE       = (40, 90, 215)
DARK_BLUE  = (20, 40, 90)
LIGHT_BLUE = (120, 170, 240)
YELLOW     = (240, 210, 40)
ORANGE     = (245, 140, 30)
PURPLE     = (140, 70, 200)
PINK       = (240, 120, 180)
CYAN       = (40, 200, 220)

# ---------------------------------------------------------------- screen
_FB = "/dev/fb0"
ON_DOUBLEEN = os.path.exists(_FB)

if ON_DOUBLEEN:
    _sys = "/sys/class/graphics/fb0/"
    WIDTH, HEIGHT = map(int, open(_sys + "virtual_size").read().split(","))
    _STRIDE = int(open(_sys + "stride").read())
else:
    WIDTH, HEIGHT = 800, 600          # preview size on a phone/PC
    _STRIDE = WIDTH * 4

_buf = bytearray(_STRIDE * HEIGHT)    # we draw here, show() copies it to the screen


def _px(color):
    r, g, b = color
    return bytes((b, g, r, 0))        # the screen wants blue, green, red


# ---------------------------------------------------------------- drawing
def clear(color=BLACK):
    """Fill the whole screen with one colour."""
    row = _px(color) * WIDTH
    for y in range(HEIGHT):
        start = y * _STRIDE
        _buf[start:start + WIDTH * 4] = row


def rect(x, y, w, h, color):
    """Filled rectangle. (x, y) is the top-left corner."""
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(WIDTH, x + w), min(HEIGHT, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    row = _px(color) * (x1 - x0)
    for yy in range(y0, y1):
        start = yy * _STRIDE + x0 * 4
        _buf[start:start + len(row)] = row


def border(x, y, w, h, color, thickness=1):
    """Outline of a rectangle."""
    t = thickness
    rect(x, y, w, t, color)
    rect(x, y + h - t, w, t, color)
    rect(x, y, t, h, color)
    rect(x + w - t, y, t, h, color)


def line(x1, y1, x2, y2, color):
    """Straight line between two points."""
    dx, dy = abs(x2 - x1), -abs(y2 - y1)
    sx, sy = (1 if x1 < x2 else -1), (1 if y1 < y2 else -1)
    err = dx + dy
    while True:
        dot(x1, y1, color)
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 >= dy: err += dy; x1 += sx
        if e2 <= dx: err += dx; y1 += sy


def dot(x, y, color):
    """A single pixel."""
    if 0 <= x < WIDTH and 0 <= y < HEIGHT:
        i = y * _STRIDE + x * 4
        _buf[i:i + 4] = _px(color)


def circle(cx, cy, r, color):
    """Filled circle."""
    for dy in range(-r, r + 1):
        half = int((r * r - dy * dy) ** 0.5)
        rect(cx - half, cy + dy, half * 2 + 1, 1, color)


def ellipse(cx, cy, rx, ry, color):
    """Filled oval. rx = half the width, ry = half the height."""
    if rx <= 0 or ry <= 0:
        return
    for dy in range(-ry, ry + 1):
        half = int(rx * max(0.0, 1 - (dy / ry) ** 2) ** 0.5)
        rect(cx - half, cy + dy, half * 2 + 1, 1, color)


def ring(cx, cy, r, color, thickness=3):
    """Outline of a circle."""
    inner = max(0, r - thickness)
    for dy in range(-r, r + 1):
        outer = int((r * r - dy * dy) ** 0.5)
        if abs(dy) < inner:
            hole = int((inner * inner - dy * dy) ** 0.5)
            rect(cx - outer, cy + dy, outer - hole, 1, color)
            rect(cx + hole + 1, cy + dy, outer - hole, 1, color)
        else:
            rect(cx - outer, cy + dy, outer * 2 + 1, 1, color)


def polygon(points, color):
    """Filled shape through a list of (x, y) corners."""
    ys = [p[1] for p in points]
    n = len(points)
    for y in range(max(0, int(min(ys))), min(HEIGHT, int(max(ys)) + 1)):
        sy = y + 0.5
        xs = []
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= sy < y2) or (y2 <= sy < y1):
                xs.append(x1 + (sy - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for a, b in zip(xs[0::2], xs[1::2]):
            rect(int(round(a)), y, int(round(b)) - int(round(a)) + 1, 1, color)


def triangle(x1, y1, x2, y2, x3, y3, color):
    """Filled triangle with three corners."""
    polygon([(x1, y1), (x2, y2), (x3, y3)], color)


def star(cx, cy, r, color, points=5):
    """Filled star."""
    import math
    pts = []
    for i in range(points * 2):
        rr = r if i % 2 == 0 else r * 0.45
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    polygon(pts, color)


def rounded_rect(x, y, w, h, r, color):
    """Rectangle with rounded corners."""
    r = max(0, min(r, w // 2, h // 2))
    rect(x + r, y, w - 2 * r, h, color)
    rect(x, y + r, w, h - 2 * r, color)
    for cx, cy in ((x + r, y + r), (x + w - r - 1, y + r), (x + r, y + h - r - 1), (x + w - r - 1, y + h - r - 1)):
        circle(cx, cy, r, color)


# ---------------------------------------------------------------- text
_FONT = bytes.fromhex("0000000000000000000000000000000000007e81a58181bd9981817e0000000000007effdbffffc3e7ffff7e00000000000000006cfefefefe7c3810000000000000000010387cfe7c38100000000000000000183c3ce7e7e718183c00000000000000183c7effff7e18183c00000000000000000000183c3c18000000000000ffffffffffffe7c3c3e7ffffffffffff00000000003c664242663c0000000000ffffffffffc399bdbd99c3ffffffffff00001e0e1a3278cccccccc780000000000003c666666663c187e18180000000000003f333f3030303070f0e00000000000007f637f6363636367e7e6c00000000000001818db3ce73cdb1818000000000080c0e0f0f8fef8f0e0c080000000000002060e1e3efe3e1e0e0602000000000000183c7e1818187e3c1800000000000000666666666666660066660000000000007fdbdbdb7b1b1b1b1b1b00000000007cc660386cc6c66c380cc67c0000000000000000000000fefefefe000000000000183c7e1818187e3c187e000000000000183c7e18181818181818000000000000181818181818187e3c18000000000000000000180cfe0c1800000000000000000000003060fe6030000000000000000000000000c0c0c0fe0000000000000000000000286cfe6c28000000000000000000001038387c7cfefe000000000000000000fefe7c7c3838100000000000000000000000000000000000000000000000183c3c3c18181800181800000000006666662400000000000000000000000000006c6cfe6c6c6cfe6c6c0000000018187cc6c2c07c060686c67c1818000000000000c2c60c183060c686000000000000386c6c3876dccccccc76000000000030303060000000000000000000000000000c18303030303030180c00000000000030180c0c0c0c0c0c1830000000000000000000663cff3c66000000000000000000000018187e18180000000000000000000000000000001818183000000000000000000000fe0000000000000000000000000000000000001818000000000000000002060c183060c080000000000000386cc6c6d6d6c6c66c380000000000001838781818181818187e0000000000007cc6060c183060c0c6fe0000000000007cc606063c060606c67c0000000000000c1c3c6cccfe0c0c0c1e000000000000fec0c0c0fc060606c67c0000000000003860c0c0fcc6c6c6c67c000000000000fec606060c18303030300000000000007cc6c6c67cc6c6c6c67c0000000000007cc6c6c67e0606060c78000000000000000018180000001818000000000000000000181800000018183000000000000000060c18306030180c060000000000000000007e00007e000000000000000000006030180c060c1830600000000000007cc6c60c181818001818000000000000007cc6c6dedededcc07c00000000000010386cc6c6fec6c6c6c6000000000000fc6666667c66666666fc0000000000003c66c2c0c0c0c0c2663c000000000000f86c6666666666666cf8000000000000fe6662687868606266fe000000000000fe6662687868606060f00000000000003c66c2c0c0dec6c6663a000000000000c6c6c6c6fec6c6c6c6c60000000000003c18181818181818183c0000000000001e0c0c0c0c0ccccccc78000000000000e666666c78786c6666e6000000000000f06060606060606266fe000000000000c6eefefed6c6c6c6c6c6000000000000c6e6f6fedecec6c6c6c60000000000007cc6c6c6c6c6c6c6c67c000000000000fc6666667c60606060f00000000000007cc6c6c6c6c6c6d6de7c0c0e00000000fc6666667c6c666666e60000000000007cc6c660380c06c6c67c0000000000007e7e5a1818181818183c000000000000c6c6c6c6c6c6c6c6c67c000000000000c6c6c6c6c6c6c66c3810000000000000c6c6c6c6d6d6d6feee6c000000000000c6c66c7c38387c6cc6c6000000000000666666663c181818183c000000000000fec6860c183060c2c6fe0000000000003c30303030303030303c0000000000000080c0e070381c0e06020000000000003c0c0c0c0c0c0c0c0c3c0000000010386cc600000000000000000000000000000000000000000000000000ff00000030180c0000000000000000000000000000000000780c7ccccccc76000000000000e06060786c666666667c0000000000000000007cc6c0c0c0c67c0000000000001c0c0c3c6ccccccccc760000000000000000007cc6fec0c0c67c0000000000001c36323078303030307800000000000000000076cccccccccc7c0ccc78000000e060606c7666666666e60000000000001818003818181818183c0000000000000606000e06060606060666663c000000e06060666c78786c66e60000000000003818181818181818183c000000000000000000ecfed6d6d6d6c6000000000000000000dc6666666666660000000000000000007cc6c6c6c6c67c000000000000000000dc66666666667c6060f000000000000076cccccccccc7c0c0c1e000000000000dc7666606060f00000000000000000007cc660380cc67c000000000000103030fc30303030361c000000000000000000cccccccccccc76000000000000000000c6c6c6c6c66c38000000000000000000c6c6d6d6d6fe6c000000000000000000c66c3838386cc6000000000000000000c6c6c6c6c6c67e060cf8000000000000fecc183060c6fe0000000000000e18181870181818180e00000000000018181818181818181818000000000000701818180e1818181870000000000076dc000000000000000000000000000000000010386cc6c6c6fe000000000000003c66c2c0c0c0c0c2663c187000000000cc0000cccccccccccc7600000000000c1830007cc6fec0c0c67c000000000010386c00780c7ccccccc76000000000000cc0000780c7ccccccc76000000000060301800780c7ccccccc760000000000386c3800780c7ccccccc760000000000000000007cc6c0c0c0c67c187000000010386c007cc6fec0c0c67c000000000000c600007cc6fec0c0c67c0000000000603018007cc6fec0c0c67c0000000000006600003818181818183c0000000000183c66003818181818183c0000000000603018003818181818183c0000000000c60010386cc6c6fec6c6c600000000386c3810386cc6fec6c6c6c6000000000c1800fe66626878686266fe000000000000000000ec36367ed8d86e0000000000003e6cccccfeccccccccce000000000010386c007cc6c6c6c6c67c000000000000c600007cc6c6c6c6c67c0000000000603018007cc6c6c6c6c67c00000000003078cc00cccccccccccc76000000000060301800cccccccccccc76000000000000c60000c6c6c6c6c6c67e060c780000c6007cc6c6c6c6c6c6c67c0000000000c600c6c6c6c6c6c6c6c67c000000000018187cc6c0c0c0c67c18180000000000386c6460f060606060e6fc00000000000066663c187e187e1818180000000000f8ccccf8c4ccdeccccccc600000000000e1b1818187e181818d870000000000018306000780c7ccccccc7600000000000c1830003818181818183c0000000000183060007cc6c6c6c6c67c000000000018306000cccccccccccc7600000000000076dc00dc6666666666660000000076dc00c6e6f6fedecec6c6c60000000000003c6c6c3e007e00000000000000000000386c6c38007c00000000000000000000303000303060c0c6c67c00000000000000000000fec0c0c0c00000000000000000000000fe0606060600000000000060e062666c183060dc860c183e00000060e062666c183066ce9a3f0606000000001818001818183c3c3c18000000000000000000366cd86c360000000000000000000000d86c366cd80000000000001144114411441144114411441144114455aa55aa55aa55aa55aa55aa55aa55aadd77dd77dd77dd77dd77dd77dd77dd771818181818181818181818181818181818181818181818f818181818181818181818181818f818f8181818181818181836363636363636f6363636363636363600000000000000fe36363636363636360000000000f818f818181818181818183636363636f606f63636363636363636363636363636363636363636363636360000000000fe06f636363636363636363636363636f606fe000000000000000036363636363636fe00000000000000001818181818f818f8000000000000000000000000000000f81818181818181818181818181818181f000000000000000018181818181818ff000000000000000000000000000000ff1818181818181818181818181818181f181818181818181800000000000000ff000000000000000018181818181818ff181818181818181818181818181f181f181818181818181836363636363636373636363636363636363636363637303f000000000000000000000000003f303736363636363636363636363636f700ff00000000000000000000000000ff00f73636363636363636363636363637303736363636363636360000000000ff00ff00000000000000003636363636f700f736363636363636361818181818ff00ff000000000000000036363636363636ff00000000000000000000000000ff00ff181818181818181800000000000000ff3636363636363636363636363636363f000000000000000018181818181f181f000000000000000000000000001f181f1818181818181818000000000000003f363636363636363636363636363636ff36363636363636361818181818ff18ff181818181818181818181818181818f80000000000000000000000000000001f1818181818181818ffffffffffffffffffffffffffffffff00000000000000fffffffffffffffffff0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f00f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0fffffffffffffff000000000000000000000000000076dcd8d8d8dc7600000000000078ccccccd8ccc6c6c6cc000000000000fec6c6c0c0c0c0c0c0c0000000000000000000fe6c6c6c6c6c6c000000000000fec6603018183060c6fe0000000000000000007ed8d8d8d8d8700000000000000000006666666666667c6060c0000000000076dc1818181818180000000000007e183c666666663c187e000000000000386cc6c6fec6c6c66c38000000000000386cc6c6c66c6c6c6cee0000000000001e30180c3e666666663c0000000000000000007edbdbdb7e00000000000000000003067edbdbf37e60c00000000000001c3060607c606060301c000000000000007cc6c6c6c6c6c6c6c60000000000000000fe0000fe0000fe00000000000000000018187e181800007e0000000000000030180c060c1830007e000000000000000c18306030180c007e0000000000000e1b1b1818181818181818181818181818181818181818d8d8d870000000000000000018007e0018000000000000000000000076dc0076dc00000000000000386c6c3800000000000000000000000000000000000018180000000000000000000000000000180000000000000000000f0c0c0c0c0cec6c6c3c1c00000000006c3636363636000000000000000000003c660c18327e000000000000000000000000007e7e7e7e7e7e7e000000000000000000000000000000000000000000")


def text(x, y, words, color=WHITE, size=1, bg=None):
    """Write text. Each letter is 8 x 16 pixels (times size). \\n starts a new line."""
    words = str(words)
    if "\n" in words:
        for n, part in enumerate(words.rstrip("\n").split("\n")):
            text(x, y + n * 16 * size, part, color, size, bg)
        return
    for i, ch in enumerate(words):
        code = ord(ch) if ord(ch) < 256 else ord("?")
        glyph = _FONT[code * 16: code * 16 + 16]
        gx = x + i * 8 * size
        if bg is not None:
            rect(gx, y, 8 * size, 16 * size, bg)
        for row, bits in enumerate(glyph):
            for col in range(8):
                if bits & (0x80 >> col):
                    if size == 1:
                        dot(gx + col, y + row, color)
                    else:
                        rect(gx + col * size, y + row * size, size, size, color)


def text_width(words, size=1):
    """How many pixels wide some text will be."""
    return len(str(words)) * 8 * size


# ---------------------------------------------------------------- widgets
class Box:
    """Something on screen you can click: has x, y, w, h."""
    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h

    def inside(self, px, py):
        return self.x <= px < self.x + self.w and self.y <= py < self.y + self.h

    def clicked(self, ev):
        """True if this event is a click inside the box."""
        return ev is not None and ev.kind == "click" and self.inside(ev.x, ev.y)


def button(x, y, label, color=BLUE, text_color=WHITE):
    """Draw a button. Returns it so you can check  .clicked(ev)."""
    w, h = text_width(label) + 24, 32
    rect(x, y, w, h, color)
    border(x, y, w, h, WHITE)
    text(x + 12, y + 8, label, text_color)
    return Box(x, y, w, h)


def window(x, y, w, h, title="", color=LIGHT_GREY, bar=BLUE):
    """Draw a window with a title bar. Returns the close button [x]."""
    rect(x + 4, y + 4, w, h, DARK_GREY)            # shadow
    rect(x, y, w, h, color)
    rect(x, y, w, 28, bar)
    text(x + 10, y + 6, title, WHITE)
    close = Box(x + w - 26, y + 4, 20, 20)
    rect(close.x, close.y, 20, 20, RED)
    text(close.x + 6, close.y + 2, "x", WHITE)
    border(x, y, w, h, BLACK)
    return close


def image(x, y, filename):
    """Draw a .bmp picture (24-bit, saved from Paint)."""
    data = open(filename, "rb").read()
    start, = struct.unpack_from("<I", data, 10)
    w, h = struct.unpack_from("<ii", data, 18)
    bpp, = struct.unpack_from("<H", data, 28)
    if bpp != 24:
        raise ValueError("Save the picture as a 24-bit BMP")
    rowsize = (w * 3 + 3) & ~3
    flip = h > 0
    h = abs(h)
    for r in range(h):
        src = start + (h - 1 - r if flip else r) * rowsize
        yy = y + r
        if not 0 <= yy < HEIGHT:
            continue
        for c in range(w):
            b, g, rr = data[src + c * 3: src + c * 3 + 3]
            dot(x + c, yy, (rr, g, b))


# ---------------------------------------------------------------- show
def show():
    """Put everything you've drawn on the screen."""
    global _cur_xy
    if ON_DOUBLEEN:
        _screen.seek(0)
        _screen.write(_buf)
        _cur_xy = None                  # the full redraw wiped the pointer
        _put_cursor()
        _screen.flush()
    else:
        _save_png("screen.png")


# ---------------------------------------------------------------- mouse pointer
# Drawn straight onto the screen (not into your drawing), so it never smudges it.
_CUR = ["X", "XX", "X.X", "X..X", "X...X", "X....X", "X.....X", "X......X", "X.......X",
        "X........X", "X.....XXXXX", "X..X..X", "X.X X..X", "XX  X..X", "X    X..X",
        "     X..X", "      XX"]
_cur_xy = None


def _cursor_spans(x, y):
    for r, row_shape in enumerate(_CUR):
        yy = y + r
        w = min(len(row_shape), WIDTH - x)
        if 0 <= yy < HEIGHT and w > 0:
            yield row_shape, yy * _STRIDE + x * 4, w


def _hide_cursor():
    global _cur_xy
    if _cur_xy is None:
        return
    for _, start, w in _cursor_spans(*_cur_xy):
        _screen.seek(start)
        _screen.write(_buf[start:start + w * 4])
    _cur_xy = None


def _put_cursor():
    global _cur_xy
    if not ON_DOUBLEEN:
        return
    _hide_cursor()
    black, white = _px(BLACK), _px(WHITE)
    for shape, start, w in _cursor_spans(mouse_x, mouse_y):
        row = bytearray(_buf[start:start + w * 4])
        for c in range(w):
            if shape[c] == "X":
                row[c * 4:c * 4 + 4] = black
            elif shape[c] == ".":
                row[c * 4:c * 4 + 4] = white
        _screen.seek(start)
        _screen.write(row)
    _screen.flush()
    _cur_xy = (mouse_x, mouse_y)


def _save_png(name):
    import zlib
    raw = bytearray()
    for y in range(HEIGHT):
        raw.append(0)
        row = _buf[y * _STRIDE: y * _STRIDE + WIDTH * 4]
        for i in range(0, len(row), 4):
            raw += bytes((row[i + 2], row[i + 1], row[i]))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 2, 0, 0, 0)) \
        + chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b"")
    open(name, "wb").write(png)
    print("(preview saved to screen.png)")


# ---------------------------------------------------------------- mouse & keys
class Event:
    """What wait() gives you.
    ev.kind is "click", "key" or "move".
    For clicks and moves: ev.x, ev.y.  For keys: ev.key ("a", "enter", "up" ...)."""
    def __init__(self, kind, x=0, y=0, key=""):
        self.kind, self.x, self.y, self.key = kind, x, y, key


mouse_x, mouse_y = WIDTH // 2, HEIGHT // 2
SPEED = 2 if WIDTH > 1280 else 1        # bigger screens get a faster pointer
_shift = False
_KEYS = {1: "esc", 14: "backspace", 15: "tab", 28: "enter", 57: " ", 103: "up", 108: "down",
         105: "left", 106: "right", 102: "home", 107: "end", 111: "delete"}
_ROWS = [(2, "1234567890-="), (16, "qwertyuiop[]"), (30, "asdfghjkl;'`"), (43, "\\zxcvbnm,./")]
_SHIFTED = dict(zip("1234567890-=[];'`\\,./", "!@#$%^&*()_+{}:\"~|<>?"))
for _start, _chars in _ROWS:
    for _i, _c in enumerate(_chars):
        _KEYS[_start + _i] = _c

_devices = []
_abs = {}        # touchpad/tablet: last absolute position
_touching = False


def _open_inputs():
    import fcntl
    for name in sorted(os.listdir("/dev/input")) if os.path.isdir("/dev/input") else []:
        if name.startswith("event"):
            try:
                fd = os.open("/dev/input/" + name, os.O_RDONLY | os.O_NONBLOCK)
                _devices.append(fd)
            except OSError:
                pass


def _abs_range(fd, axis):
    import fcntl, array
    buf = array.array("i", [0] * 6)
    try:
        fcntl.ioctl(fd, 0x80184540 + axis, buf)   # EVIOCGABS
        return buf[1], buf[2]
    except OSError:
        return 0, 0


def wait():
    """Wait until the mouse clicks or a key is pressed, then return an Event."""
    global mouse_x, mouse_y, _shift, _touching
    if not ON_DOUBLEEN:
        got = input("click x y  /  type a key: ").strip()
        parts = got.split()
        if len(parts) == 2 and all(p.isdigit() for p in parts):
            return Event("click", int(parts[0]), int(parts[1]))
        return Event("key", key=got or "enter")
    import select
    if not _devices:
        _open_inputs()
    if not _devices:
        rect(0, HEIGHT - 24, WIDTH, 24, RED)
        text(8, HEIGHT - 20, "No mouse or keyboard found - see data/devices.txt on the stick", WHITE)
        show()
        while True:
            time.sleep(3600)
    while True:
        ready, _, _ = select.select(_devices, [], [])
        moved = False
        for fd in ready:
            while True:
                try:
                    data = os.read(fd, 24 * 64)
                except BlockingIOError:
                    break
                for i in range(0, len(data) - 23, 24):
                    _, _, etype, code, value = struct.unpack_from("qqHHi", data, i)
                    if etype == 2:                                  # mouse moved
                        if code == 0: mouse_x = min(max(mouse_x + value * SPEED, 0), WIDTH - 1); moved = True
                        if code == 1: mouse_y = min(max(mouse_y + value * SPEED, 0), HEIGHT - 1); moved = True
                    elif etype == 3 and code in (0, 1):             # touchpad / tablet
                        lo, hi = _abs_range(fd, code)
                        if hi > lo:
                            size = WIDTH if code == 0 else HEIGHT
                            pos = (value - lo) * size // (hi - lo)
                            if code == 0: mouse_x = min(max(pos, 0), WIDTH - 1)
                            else: mouse_y = min(max(pos, 0), HEIGHT - 1)
                            moved = True
                    elif etype == 1:                                # button or key
                        if code in (42, 54):
                            _shift = value != 0
                        elif code in (0x110, 0x14a) and value == 1:  # left click / touchpad tap
                            _put_cursor()
                            return Event("click", mouse_x, mouse_y)
                        elif value in (1, 2) and code in _KEYS:
                            k = _KEYS[code]
                            if _shift:
                                k = _SHIFTED.get(k, k.upper())
                            return Event("key", key=k)
        if moved:
            _put_cursor()


def ask(question, width=520):
    """Show a question box, let the user type, return what they typed (Enter = done)."""
    if not ON_DOUBLEEN:
        return input(str(question) + " ")
    x, y, h = (WIDTH - width) // 2, HEIGHT // 2 - 60, 120
    saved = [bytes(_buf[(y + r) * _STRIDE + x * 4:(y + r) * _STRIDE + (x + width + 4) * 4]) for r in range(h + 4)]
    answer = ""
    while True:
        rect(x + 4, y + 4, width, h, DARK_GREY)
        rect(x, y, width, h, WHITE)
        border(x, y, width, h, BLUE, 2)
        text(x + 16, y + 16, str(question)[: (width - 32) // 8], BLACK)
        rect(x + 16, y + 52, width - 32, 32, LIGHT_GREY)
        text(x + 24, y + 60, (answer + "_")[-((width - 48) // 8):], BLACK)
        text(x + 16, y + 94, "Press Enter when done", GREY)
        show()
        ev = wait()
        if ev.kind != "key":
            continue
        if ev.key == "enter":
            break
        if ev.key == "backspace":
            answer = answer[:-1]
        elif len(ev.key) == 1:
            answer += ev.key
    for r, row in enumerate(saved):
        start = (y + r) * _STRIDE + x * 4
        _buf[start:start + len(row)] = row
    show()
    return answer


def draw_mouse():
    """Draw a small arrow where the mouse is (call before show())."""
    for i in range(12):
        rect(mouse_x, mouse_y + i, max(1, i // 2), 1, WHITE)
    line(mouse_x, mouse_y, mouse_x, mouse_y + 12, BLACK)


# ---------------------------------------------------------------- setup
if ON_DOUBLEEN:
    _screen = open(_FB, "r+b")
    try:                                    # stop the text console drawing over us
        import fcntl
        _tty = os.open("/dev/tty0", os.O_RDWR)
        fcntl.ioctl(_tty, 0x4B3A, 1)        # KDSETMODE -> graphics
        atexit.register(lambda: fcntl.ioctl(_tty, 0x4B3A, 0))
    except OSError:
        pass

def _report():
    """Saves what Doubleen detected to data/ on the stick (for fixing problems)."""
    if not (ON_DOUBLEEN and os.path.isdir("/data")):
        return
    try:
        with open("/data/devices.txt", "w") as f:
            f.write("Screen: %d x %d\n\n" % (WIDTH, HEIGHT))
            f.write(open("/proc/bus/input/devices").read() or "(no input devices)\n")
        fd = os.open("/dev/kmsg", os.O_RDONLY | os.O_NONBLOCK)
        lines = []
        while True:
            try:
                lines.append(os.read(fd, 8192).decode(errors="ignore").split(";", 1)[-1].rstrip())
            except OSError:
                break
        os.close(fd)
        with open("/data/boot-log.txt", "w") as f:
            f.write("\n".join(lines) + "\n")
        os.sync()
    except OSError:
        pass


if ON_DOUBLEEN:
    _report()

if __name__ == "__main__":
    # python3 gui.py  -> a small demo
    clear(DARK_BLUE)
    rect(0, 0, WIDTH, 32, BLUE)
    text(10, 8, "Doubleen OS", WHITE)
    close = window(120, 100, 420, 240, "Welcome")
    text(140, 150, "Hello from Doubleen!", BLACK)
    text(140, 180, "BIG", RED, size=3)
    ok = button(140, 270, "OK")
    circle(470, 230, 40, ORANGE)
    show()
    while True:
        ev = wait()
        if ok.clicked(ev) or close.clicked(ev) or ev.key in ("q", "esc"):
            break
