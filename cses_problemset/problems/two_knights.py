"""
Two Knights - https://cses.fi/problemset/task/1072/
"""

import math


def two_knights(n):
    """
    Calculate the area and then subtract all ways you can make a 3x2
    rectangle.

    Calculate for the rectangle being vertical first, and then just
    multiply by 2 since the area will always be a square.
    """
    return math.comb(n * n, 2) - ((n - 1) * (n - 2) * 4)


if __name__ == "__main__":
    n = int(input())
    print(*(two_knights(i + 1) for i in range(n)), sep="\n")
