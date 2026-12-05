"""
Number Spiral - https://cses.fi/problemset/task/1071
"""


def number_spiral(y: int, x: int) -> int:
    """
    Observations:
    - On odd numbered columns, the top right number is the area.
    - On even numbered rows, the bottom left number is the area.
    - The max coordinate will be more helpful, it identifies the
      largest possible square the answer will be in.
    """

    if y > x:
        if y % 2 == 0:
            return y * y - (x - 1)
        else:
            return (y - 1) * (y - 1) + x
    else:
        if x % 2 != 0:
            return x * x - (y - 1)
        else:
            return (x - 1) * (x - 1) + y


if __name__ == "__main__":
    tests = []
    for _ in range(int(input())):
        tc = [int(i) for i in input().split()]
        tests.append(tc)

    for y, x in tests:
        print(number_spiral(y, x))
