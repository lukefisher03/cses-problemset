"""
Weird Algorithm - https://cses.fi/problemset/task/1068/
"""

from utils import procedure_timer, calculate_percent_faster


def werid_algorithm(n, l):
    # Can be simulated elegantly with some simple recursion
    # Iteration is practically more efficient, but recursion
    # is a simple formulation of the problem.
    l.append(n)
    if n == 1:
        return l
    return werid_algorithm(n // 2, l) if n % 2 == 0 else werid_algorithm(n * 3 + 1, l)


def weird_algorithm_iterative(n):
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

if __name__ == "__main__":
    n = int(input())

    with procedure_timer("Weird Algorithm Recursive") as t1:
        a = werid_algorithm(n, [])
    with procedure_timer("Weird Algorithm Iterative") as t2:
        b = weird_algorithm_iterative(n)

    print(" ".join(map(str, a)))
    print(" ".join(map(str, b)))

    print(f"'{t2.procedure_name}' is {calculate_percent_faster(t2,t1):.4f}% faster than '{t1.procedure_name}'")