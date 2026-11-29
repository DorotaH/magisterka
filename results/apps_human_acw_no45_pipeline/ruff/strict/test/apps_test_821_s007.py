"""
Codeforces Round 427 Div 2 Problem A

Author  : chaotic_iak
Language: Python 3.5.2
"""

################################################### SOLUTION


def main():
    s, v1, v2, t1, t2 = read()
    l1 = v1 * s + 2 * t1
    l2 = v2 * s + 2 * t2
    if l2 > l1:
        return "First"
    return "Second" if l2 < l1 else "Friendship"


#################################################### HELPERS


def read(callback=int):
    return list(map(callback, input().strip().split()))


def write(value, end="\n"):
    if value is None:
        return
    try:
        if not isinstance(value, str):
            value = " ".join(map(str, value))
    except:
        pass
    print(value, end=end)


write(main())
