"""
Repetitions - https://cses.fi/problemset/task/1069
"""


def repetitions(seq: list[str]) -> int:
    """Find longest repetition in a sequence."""

    if not seq:
        return 0

    mx, cur = 1, 1
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            cur += 1
            mx = max(mx, cur)
        else:
            cur = 1
    return mx


if __name__ == "__main__":
    seq = input()
    print(repetitions(seq))
