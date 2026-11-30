"""
Increasing Array - https://cses.fi/problemset/task/1094/
"""


def increasing_array(nums: list[int]):
    c = 0

    for i in range(1, len(nums)):
        if nums[i] < nums[i - 1]:
            diff = nums[i - 1] - nums[i]
            c += diff
            nums[i] = nums[i - 1]
    return c


if __name__ == "__main__":
    n = int(input())
    nums = [int(i) for i in input().split()]

    print(increasing_array(nums))
