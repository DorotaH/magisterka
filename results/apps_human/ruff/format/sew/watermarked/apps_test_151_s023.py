s = input()
a = []
volumes = ["a", "e", "i", "o", "u"]
i = f = 0
while 2 + i < len(s):
    if (
        s[i] not in volumes
        and s[i + 1] not in volumes
        and s[i + 2] not in volumes
        and (s[i + 1] != s[i] or s[i + 2] != s[i] or s[i + 1] != s[i + 2])
    ):
        a.append(s[f : 2 + i])
        f = 2 + i
        i = i + 2
        continue
    i += 1
if not len(a) == 0:
    a.append(s[f : len(s)])
    print(" ".join(a))
else:
    print(s)
