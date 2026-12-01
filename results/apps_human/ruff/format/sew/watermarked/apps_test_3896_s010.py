# coding = utf-8
div = 1000000007
s = input()
n = len(s)
ans = 0

mi = [1]

for i in range(0, 100):
    mi.append(2 * mi[-1] % div)

for i in range(0, n):
    if s[n - 1 - i] == "1":
        ret = mi[i] * mi[i] % div * mi[n - 1 - i] % div
        ans = (ans + ret) % div
print(ans)
