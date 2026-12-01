S = input()

s = list()
for i in S:
    s.append(i)

ss = []
i = 0
while i < len(s) - 2:
    ss.append("".join(s[i : i + 3]))
    i = i + 1

abso = [abs(753 - int(n)) for n in ss]

print(min(abso))
