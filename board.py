"""
Board module
"""

from copy import deepcopy
from math import ceil
from typing import Iterable, Literal, Tuple

from coordinates import Coordinate


def create_line(coord: Coordinate, direction: Tuple[int, int]):
    """Create a line starting from the given coordinate in the given direction"""

    line = [coord.index]

    curr = coord

    while curr.next(*direction):
        new_curr = curr.next(*direction)

        line.append(new_curr.index)

        curr = new_curr

    return line


def create_lines(size: int):
    """Create all lines on the board"""

    lines: list[list[int]] = []

    for i in range(size ** 2):
        coord = Coordinate(limit=size, index=i)

        if coord.is_left():
            lines.append(create_line(coord, (1, 0)))

        if coord.is_upper():
            lines.append(create_line(coord, (0, 1)))

        if coord.is_upper_left_corner():
            lines.append(create_line(coord, (1, 1)))

        if coord.is_upper_right_corner():
            lines.append(create_line(coord, (-1, 1)))

    return lines


class Board:
    def __init__(self, size: int):
        self.size = size

        self.__grid = ['' for _ in range(size ** 2)]
        self.__lines = create_lines(size)

    def __getitem__(self, key: int) -> str:
        return self.__grid[key]

    def __setitem__(self, key: int, value: str):
        self.__grid[key] = value

    def items(self):
        """Iterate over all items in the board"""

        yield from enumerate(self.__grid)

    def clear(self):
        "Empty the board"

        self.__grid = ['' for _ in range(len(self.__grid))]

    def clone(self):
        "Clone the board"

        return deepcopy(self)

    def get_winner(self) -> Literal['X', 'O'] | None:
        "Get the winner of the board"

        for line in self.__lines:
            first = self.__grid[line[0]]

            # If the line starts empty, continue to the next line
            if first == '':
                continue

            for i in line:
                # If the line is not consistently filled, break out and continue to the next line
                if self.__grid[i] != first:
                    break
            else:
                # If the loop exited normally, there is a winner so return the first element
                return first

    def possible_moves(self, moves: Iterable[int] = None):
        """Get all possible moves on the board, and limit to given moves if provided"""

        possible_moves = filter(lambda i: self.__grid[i] == '', range(len(self.__grid)))

        if moves is None:
            return list(possible_moves)

        return list(set(possible_moves) & set(moves))

    def select_moves(self):
        """
        Select all moves from the board that should be considered in the minimax algorithm.
        If the board can be rotated, not all possible moves need to be considered.
        """

        moves = self.possible_moves()

        # Check if the board can be mirrored
        for n in range(self.size ** 2):
            i = Coordinate(limit=self.size, index=n)
            j = i.rotated(2)

            # If the board can not be mirrored, return all possible moves
            if self.__grid[i.index] != self.__grid[j.index]:
                return moves

        # Only return moves that should be considered
        moves = self.possible_moves(range(ceil(self.size ** 2 / 2)))

        # Check if the board can be rotated 90 degrees
        for n in range(self.size ** 2):
            i = Coordinate(limit=self.size, index=n)
            j = i.rotated()

            # If the board can not be rotated, return all possible moves
            if self.__grid[i.index] != self.__grid[j.index]:
                return moves

        # Only return moves that should be considered
        moves.clear()

        for i in self.possible_moves():
            c = Coordinate(limit=self.size, index=i)

            if c.is_upper_left_corner(c.depth) or c.is_upper_border(c.depth) or c.is_center():
                moves.append(i)

        return moves

    def set_size(self, size: int):
        """Set the size of the board"""

        self.size = size

        self.__grid = ['' for _ in range(size ** 2)]
        self.__lines = create_lines(size)
