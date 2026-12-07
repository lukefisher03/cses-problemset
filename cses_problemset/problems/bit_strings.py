"""
Bit Strings - https://cses.fi/problemset/task/1617
"""

MOD = 10 ** 9 + 7

def bit_strings(n) -> int:
    """
    Fundamental counting principle. If there are m ways to do one thing
    and n ways to do another. There are m X n ways to do both.

    The answer is 2^n. Since we're doubling each time (2x2x2x2...)
    we can just use a bit shift.
    
    We could use fast exponentiation for a logarithmic time complexity.
    But for this problem, bit shifting works fine.
    """
    res = 1

    for _ in range(n):
        res <<= 1
        res %= MOD
    return res

if __name__ == "__main__":
    n = int(input())

    print(bit_strings(n))