"""
Permutations - https://cses.fi/problemset/task/1070
"""


def permutations(n):
    """
    Return a "beautiful" permutation of the numbers 1...n.

    "Beautiful" means that our final permutation of 1...n
    doesn't have any adjacent numbers that have a difference
    of 1.

    There's no solution up to n = 4. Otherwise, simply list
    all odd and then even numbers up to n.
    """

    if n == 1:
        return [1]
    if n < 4:
        return []

    even = []
    odd = []

    for i in range(1, n + 1):
        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)
    return even + odd


if __name__ == "__main__":
    n = int(input())
    ans = permutations(n)

    if not ans:
        print("NO SOLUTION")
    else:
        print(" ".join(str(i) for i in ans))
