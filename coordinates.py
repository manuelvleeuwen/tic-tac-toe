"""
Coordinates module
"""

from copy import deepcopy
from math import ceil


class Coordinate:
    """
    Represents a coordinate on a square grid.
    Can be initialized with either x and y values or the index on the board.
    """

    def __init__(self, *, limit: int, index: int = None):
        if not isinstance(limit, int) or limit < 2:
            raise ValueError('No valid limit provided')

        self.limit = limit

        if index not in range(limit ** 2):
            raise ValueError('Invalid index provided')

        self.x = index % limit
        self.y = index // limit

    def __negate(self, n: int):
        """Distance of n from the opposite edge of the board"""

        return (self.limit - 1) - n

    def __abs(self, n: int):
        """Smallest distance of n from either edge of the board"""

        if n < ceil(self.limit / 2):
            return n

        return self.__negate(n)

    def __is_valid(self):
        """Whether the coordinate has an existing position on the board"""

        return self.x in range(self.limit) and self.y in range(self.limit)

    # Position checkers
    # Not all are included, just ones that are used (in)directly in this project

    def is_corner(self, depth: int = 0):
        """Whether the coordinate is a corner at the given depth"""

        if not self.__is_valid() or self.is_center():
            return False

        return self.__abs(self.x) == self.__abs(self.y) == depth

    def is_upper_corner(self, depth: int = 0):
        """Whether the coordinate is an upper corner at the given depth"""

        return self.is_corner(depth) and self.y == depth

    def is_left_corner(self, depth: int = 0):
        """Whether the coordinate is a left corner at the given depth"""

        return self.is_corner(depth) and self.x == depth

    def is_right_corner(self, depth: int = 0):
        """Whether the coordinate is a right corner at the given depth"""

        return self.is_corner(depth) and self.x == self.__negate(depth)

    def is_upper_left_corner(self, depth: int = 0):
        """Whether the coordinate is an upper left corner at the given depth"""

        return self.is_upper_corner(depth) and self.is_left_corner(depth)

    def is_upper_right_corner(self, depth: int = 0):
        """Whether the coordinate is an upper right corner at the given depth"""

        return self.is_upper_corner(depth) and self.is_right_corner(depth)

    def is_border(self, depth: int = 0):
        """Whether the coordinate is on a border at the given depth"""

        if not self.__is_valid() or self.is_corner(depth) or self.is_center():
            return False

        return self.depth == depth and depth in (self.__abs(self.x), self.__abs(self.y))

    def is_upper_border(self, depth: int = 0):
        """Whether the coordinate is on the upper border at the given depth"""

        return self.is_border(depth) and self.y == depth

    def is_upper(self, depth: int = 0):
        """Whether the coordinate is on the upper side at the given depth"""

        return self.y == depth

    def is_left(self, depth: int = 0):
        """Whether the coordinate is on the left side at the given depth"""

        return self.x == depth

    def is_center(self):
        """Whether the coordinate is the center of the board"""

        if not self.__is_valid():
            return False

        return self.limit % 2 == 1 and self.x == self.y == self.limit // 2

    def rotated(self, n: int = 1):
        """Rotate the coordinate n times"""

        clone = deepcopy(self)

        for _ in range(n % 4):
            clone.x, clone.y = self.__negate(clone.y), clone.x

        return clone

    def next(self, x: int, y: int):
        """Generate the next coordinate by moving x and y steps from the current coordinate"""

        c = deepcopy(self)

        c.x += x
        c.y += y

        return c if Coordinate.__is_valid(c) else None

    @property
    def depth(self):
        "The depth of the coordinate"

        return min(self.__abs(self.x), self.__abs(self.y))

    @property
    def index(self):
        """The index of the coordinate on the board"""

        return int(f'{self.y}{self.x}', base=self.limit)
