t = input()
z = t.count("a")
q = (len(t) - z) // 2
s = t[: q + z]
ss, p = t[q + z :], "".join([i for i in s if i != "a"])
if not p == ss:
    print(":(")
else:
    print(s)
