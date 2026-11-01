"""Doubleen OS colours and screen helpers.

Use in your program:   from colors import *
Then:                  print(GREEN + "Hello" + RESET)

All of these work on the Doubleen screen (Linux console),
in Termux, and in the Windows/WSL terminal.
"""

# ---- Text colours ------------------------------------------------
BLACK   = "\033[30m"
RED     = "\033[31m"
GREEN   = "\033[32m"
YELLOW  = "\033[33m"
BLUE    = "\033[34m"
PURPLE  = "\033[35m"
CYAN    = "\033[36m"
WHITE   = "\033[37m"

# Bright versions (same names as your v0.04 colour edition)
GREY          = "\033[90m"
BRIGHT_RED    = "\033[91m"
BRIGHT_GREEN  = "\033[92m"
BRIGHT_YELLOW = "\033[93m"
BRIGHT_BLUE   = "\033[94m"
BRIGHT_PURPLE = "\033[95m"
BRIGHT_CYAN   = "\033[96m"
BRIGHT_WHITE  = "\033[97m"

# ---- Background colours -------------------------------------------
BG_BLACK  = "\033[40m"
BG_RED    = "\033[41m"
BG_GREEN  = "\033[42m"
BG_YELLOW = "\033[43m"
BG_BLUE   = "\033[44m"
BG_PURPLE = "\033[45m"
BG_CYAN   = "\033[46m"
BG_WHITE  = "\033[47m"

# ---- Styles -------------------------------------------------------
BOLD      = "\033[1m"
UNDERLINE = "\033[4m"
REVERSE   = "\033[7m"     # swaps text and background colour
RESET     = "\033[0m"     # back to normal - put this after coloured text

# ---- Screen helpers -----------------------------------------------
CLEAR       = "\033[2J\033[H"   # wipe the screen, cursor to top-left
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"


def clear():
    """Clear the whole screen."""
    print(CLEAR, end="", flush=True)


def move(row, col):
    """Put the cursor at a row and column (top-left is 1, 1)."""
    print(f"\033[{row};{col}H", end="", flush=True)


def color(text, *styles):
    """Return coloured text, e.g.  print(color("Hi", BOLD, GREEN))"""
    return "".join(styles) + str(text) + RESET


def title_bar(text, bg=BG_BLUE, fg=BRIGHT_WHITE, width=60):
    """A full-width coloured bar - handy for a UI header."""
    print(bg + fg + BOLD + " " + text.ljust(width - 1) + RESET)


if __name__ == "__main__":
    # Run  python3 colors.py  to see every colour
    clear()
    title_bar("Doubleen OS colours")
    for name in ["RED", "GREEN", "YELLOW", "BLUE", "PURPLE", "CYAN", "WHITE",
                 "GREY", "BRIGHT_RED", "BRIGHT_GREEN", "BRIGHT_YELLOW",
                 "BRIGHT_BLUE", "BRIGHT_PURPLE", "BRIGHT_CYAN", "BRIGHT_WHITE"]:
        print(globals()[name] + name + RESET)
    for name in ["BG_RED", "BG_GREEN", "BG_YELLOW", "BG_BLUE", "BG_PURPLE", "BG_CYAN", "BG_WHITE"]:
        print(globals()[name] + BLACK + " " + name + " " + RESET)
    print(color("Bold green", BOLD, GREEN), color("Reversed", REVERSE))
