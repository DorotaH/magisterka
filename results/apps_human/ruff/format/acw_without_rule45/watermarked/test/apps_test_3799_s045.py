def ARC064D():
    s = list(input())
    key = 1 if s[0] == s[-1] else -1
    if len(s) % 2 != 0:
        key *= -1

    if key == 1:
        print("First")
    else:
        print("Second")


ARC064D()
