#!/usr/bin/env python3
"""Tryouts.

1.- Just draw the "pit" and a block.
"""


import curses


class SizeError(Exception):
    ...


class Block:
    def __init__(self):
        ...

    def move_left(self):
        ...

    def move_right(self):
        ...

    def rotate_clockwise(self):
        ...

    def rotate_counterclockwise(self):
        ...

    def fall(self):
        ...

    def width(self):
        ...

    def height(self):
        ...


class Square(Block):
    def __init__(self, y: int, x: int, colour):
        self.y = y
        self.x = x
        self.colour = colour
        self.shapes = [
            [
                "....",
                "...."
            ]
        ]
        self.current_shape = 0

    def width(self) -> int:
        shape = self.shapes[self.current_shape]
        width = 0
        for line in shape:
            width = max(width, len(line))
        return width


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

        self.fill_pit()
        curses.doupdate()
        self.screen.getch()

        self.example_block()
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
        self.outer = outer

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

        self.inner = inner

    def fill_pit(self):
        """Let's try something to test how things work."""
        height, width = self.inner.getmaxyx()
        filling = ['.' * width for i in range(height)]

        self.paint_pit(filling)

    def paint_pit(self, lines: list[str]):
        self.inner.clear()
        for i, line in enumerate(lines):
            self.inner.move(i, 0)
            self.inner.insstr(line)
        self.inner.noutrefresh()

    def paint_grid(self, lines: list[list[tuple[str, int]]]):
        self.inner.clear()
        for i, line in enumerate(lines):
            for j, char in enumerate(line):
                self.inner.move(i, j)
                self.inner.insch(char[0], char[1])

        self.inner.noutrefresh()

    def put_block(self, block: Block,
                  grid: list[list[tuple[str, int]]]) -> None:
        """A very simple implementation. No checks."""

        block_chars = block.shapes[block.current_shape]
        column = block.x * 2  # TODO: Use col_width and not a magic number!
        for i, line in enumerate(block_chars):
            line_num = block.y + i
            for i, char in enumerate(line):
                if char != " ":
                    grid[line_num][column+i] = (' ', block.colour)

    def example_block(self):
        curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_BLUE)
        block = Square(0, 4, curses.color_pair(1))
        height, width = self.inner.getmaxyx()

        grid = [[(' ', 0) for _ in range(width)] for _ in range(height)]

        self.put_block(block, grid)
        self.paint_grid(grid)


if __name__ == "__main__":
    curses.wrapper(Game)
