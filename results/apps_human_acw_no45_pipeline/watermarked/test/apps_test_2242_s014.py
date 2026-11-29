s = input()
t = s[::-1]
n = len(s)
resid = [0] * 2019
resid[0] = 1
csum = 0
powoften = 1
for i in range(n):
    csum = (csum + int(t[i]) * powoften) % 2019
    powoften = (powoften * 10) % 2019
    resid[csum] += 1
ans = sum((resid[i] - 1) * resid[i] // 2 for i in range(2019))
print(ans)
