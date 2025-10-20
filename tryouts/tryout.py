#!/usr/bin/env python3
"""Tryouts.

1.- Just draw the "pit" and a block.
"""


import curses


class SizeError(Exception):
    ...


class Game:
    def __init__(self, _):
        self.screen = curses.newwin(0, 0)
        self.init()

    def init(self):
        curses.start_color()
        curses.use_default_colors()
        curses.curs_set(False)
        self.get_size()
        self.screen.addstr("Hello, Typetris!")
        self.screen.noutrefresh()

        self.make_pit()
        curses.doupdate()
        self.screen.getch()

    def get_size(self):
        self.height, self.width = self.screen.getmaxyx()

    def make_pit(self):
        col_width = 2
        row_height = 1
        pit_height = 20 * row_height
        pit_width = 10 * col_width

        outer_width = pit_width + 2
        outer_height = pit_width + 1

        if outer_height > self.height or outer_width > self.width:
            raise SizeError("Screen is too small!")

        outer_y = (self.height - outer_height) // 2
        outer_x = (self.width - outer_width) // 2
        outer = curses.newwin(outer_height, outer_width, outer_y, outer_x)

        outer.box()
        outer.addch('┐')
        outer.move(0, outer_width - 1)
        outer.addch('┌')

        outer.noutrefresh()

        inner_y = outer_y
        inner_x = outer_x + 1

        inner = curses.newwin(pit_height, pit_width, inner_y, inner_x)
        inner.addstr("into the pit!".center(pit_width))
        inner.noutrefresh()


if __name__ == "__main__":
    curses.wrapper(Game)
