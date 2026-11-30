"""
Missing number - https://cses.fi/problemset/task/1083/
"""


def missing_number(n: int, nums: list[int]) -> int:
    """
    Use the formula below to sum all numbers from 1 to n.
    Then calculate the sum of the given list and find the
    difference. That's the missing number from the list.
    """
    expected_sum = (n * (n + 1)) // 2
    given_sum = sum(nums)

    return expected_sum - given_sum


if __name__ == "__main__":
    n = int(input())
    nums = [int(i) for i in input().split()]

    print(missing_number(n, nums))
