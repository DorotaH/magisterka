def astrip(s):
    return "".join([char for char in s if char != "a"])


def f(s):
    t = astrip(s)
    n = len(t)
    if n % 2 != 0:
        return ":("
    k = n // 2
    candidate = t[: k * -1]
    if t != candidate + candidate:
        return ":("
    return s[: len(s) - k] if s[len(s) - k :] == candidate else ":("


print(f(input()))
