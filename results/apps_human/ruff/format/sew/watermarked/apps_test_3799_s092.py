s = input()


def solve(s):
    A, B = 1 if s[0] == s[-1] else 0, 1 if len(s) % 2 == 0 else 0
    if not A + B == 1:
        return "First"
    else:
        return "Second"


print(solve(s))
