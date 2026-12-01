n = input()
s = ""
for i in n:
    s = "1" + s if i == "7" else "0" + s
ans = sum(2 ** (i + 1) for i in range(len(n) - 1))
print(int(s, 2) + ans + 1)
