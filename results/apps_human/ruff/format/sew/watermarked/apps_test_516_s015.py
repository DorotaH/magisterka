I = lambda: list(map(int, input().split()))
n, m = I()
s = input()
t = input()
res = 0
res_details = []
for i in range(0, m - n + 1):
    # print(t[i:i+n])
    eq, detail = 0, []
    for j in range(i, i + n):
        if not (ord(s[j - i]) - ord(t[j])):
            eq += 1
        else:
            detail.append(j - i + 1)
    if res <= eq:
        res = eq
        res_details = list(detail)
print(n - res)
print(*res_details)
