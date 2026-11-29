s = input()
t = "".join(i for i in s if i != "a")
if len(t) % 2:
    print(":(")
    return
q = t[: len(t) // 2]
w = t[len(t) // 2 :]
if q != w:
    print(":(")
    return
cnt = 0
if len(q) != 0 and s[-len(q) :] == q:
    print(s[: -len(q)])
elif len(q) == 0:
    print(s)
else:
    print(":(")
