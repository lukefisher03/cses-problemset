"""
Trailing Zeros - https://cses.fi/problemset/task/1618/
"""


def trailing_zeros(n) -> int:
    """
    Finding the number of trailing zeros is the same as finding
    how many times n! is divisible by 10. If a number is divisible
    by 10, than the set {2,5} will be in it's prime factorization.
    Example: 20's prime factorization is: 2 * 2 * 5, 10 is
    contained in the prime factors via {2,5}. Therefore, to find
    the number of trailing zeros in n! we can count how many times
    the set {2,5} appears in its prime factorization. There
    will always be more 2s than 5s in the prime factorization since
    there's more multiples of 2 than there are 5 in [1,n]. So simply
    counting the 5 factors will suffice.

    We can do this in log5(n) time by doing floor division
    of n with multiples of 5 while the multiple is less than or equal to n.

    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25
            x         x              x              x              x

    Prime factorizations of the multiples of 5
    up to 25
    5 = 5
    10 = 5 * 2
    15 = 5 * 3
    20 = 5 * 2 * 2
    25 = 5 * 5

    The answer is 6

    25 // 5 = 5
    25 // 25 = 1

    5 + 1 = 6
    """

    f = 5
    res = 0

    while f <= n:
        res += n // f
        f *= 5

    return res


if __name__ == "__main__":
    n = int(input())

    print(trailing_zeros(n))
