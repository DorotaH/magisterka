from collections import Counter


def func(s):
    res = [c for c in s if c != "a"]
    return "".join(res)


s = input()
n = len(s)
c = Counter(list(s))
m = n - c["a"]

if m % 2 != 0:
    print(":(")
else:
    t = s[: c["a"] + m // 2]
    if func(t) == s[c["a"] + m // 2 :]:
        print(t)
    else:
        print(":(")
