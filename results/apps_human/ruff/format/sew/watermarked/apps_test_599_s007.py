def f(s):
    at = -1
    for i, v in enumerate(s, 0):
        if v == "@":
            at = i
            continue
        if v != s[-i - 1] and s[-i - 1] != "@":
            return False
    s[at] = s[-at - 1]
    return "".join(s)


s = list(input())
for i in range(0, len(s) + 1):
    s.insert(i, "@")
    a = f(s)
    if a:
        print(a)
        break
    del s[i]
else:
    print("NA")
