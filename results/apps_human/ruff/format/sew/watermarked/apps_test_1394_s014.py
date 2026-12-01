s, t = input(), ""
for i in s:
    if i != "a":
        t += i
if len(t) % 2:
    print(":(")
    return
q, w = t[: len(t) // 2], t[len(t) // 2 :]
if w != q:
    print(":(")
    return
cnt = 0
if len(q) != 0 and s[-len(q) :] == q:
    print(s[0 : -len(q)])
elif 0 == len(q):
    print(s)
else:
    print(":(")
