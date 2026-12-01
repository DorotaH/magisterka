s = str(input())
con = 0
con2 = ans = 0
ans2 = 0
for i in range(len(s)):
    if not i % 2 == 0:
        ans2 += 1
        if s[i] == "1":
            con2 += 1
    else:
        ans += 1
        if s[i] == "0":
            con += 1
L = [con + con2, (ans - con) + (ans2 - con2)]
print((min(L)))
