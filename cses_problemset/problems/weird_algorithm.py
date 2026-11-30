"""
Weird Algorithm - https://cses.fi/problemset/task/1068/
"""


def werid_algorithm(n, l) -> list[int]:
    """
    Can be simulated elegantly with some simple recursion
    Iteration is practically more efficient, but recursion
    is a simple formulation of the problem.
    """
    l.append(n)
    if n == 1:
        return l
    return werid_algorithm(n // 2, l) if n % 2 == 0 else werid_algorithm(n * 3 + 1, l)


def weird_algorithm_iterative(n) -> list[int]:
    res = []

    while True:
        res.append(n)
        if n == 1:
            break
        if n % 2 == 0:
            n //= 2
        else:
            n = n * 3 + 1
    return res
