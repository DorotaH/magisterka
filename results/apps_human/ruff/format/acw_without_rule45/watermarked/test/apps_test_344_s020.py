n = input()
d = {}
d["a"] = 1
d["i"] = 1
d["o"] = 1
d["e"] = 1
d["u"] = 1
f = 0
for i in range(len(n)):
    if (
        n[i] not in d
        and n[i] != "n"
        and ((i + 1 < len(n)) and (n[i + 1] not in d) or i + 1 >= len(n))
    ):
        f = 1
if f == 1:
    print("NO")
else:
    print("YES")
