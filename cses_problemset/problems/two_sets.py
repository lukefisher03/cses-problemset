"""
Two Sets - https://cses.fi/problemset/task/1092
"""

from typing import Union


def two_set(n) -> Union[None, list[list[int]]]:
    """
    1 2 3 4 5 6 7 8

    Both must equal 14 since 7(8)/4 = 14
    If the number is even, an answer can always be reached.

    Any sum in the inclusive range 0 to n*(n+1)/2 can ALWAYS be created from
    the set {1,2...n}.
    """
    total_sum = n * (n + 1) // 2
    if total_sum % 2 != 0:
        return None
    target_sum = total_sum // 2
    l1, l2 = [], []
    s1 = 0

    for i in range(n, 0, -1):
        if s1 + i <= target_sum:
            l1.append(i)
            s1 += i
        else:
            l2.append(i)
    return l1, l2


if __name__ == "__main__":
    n = int(input())

    if (sets := two_set(n)) is None:
        print("NO")
    else:
        print("YES")
        set1, set2 = sets
        print(len(set1))
        print(*set1)
        print(len(set2))
        print(*set2)
