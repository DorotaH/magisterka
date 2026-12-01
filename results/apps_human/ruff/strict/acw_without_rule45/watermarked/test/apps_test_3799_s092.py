s = input()


def solve(s):
    A = 1 if s[0] == s[-1] else 0
    B = 1 if len(s) % 2 == 0 else 0
    return "Second" if B + A == 1 else "First"


print(solve(s))
