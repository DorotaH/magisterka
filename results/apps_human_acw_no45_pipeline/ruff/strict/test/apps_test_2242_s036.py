s = list(map(int, input()))
s.reverse()
t = len(s)
mod = 2019

arr = [0] * (t + 1)
arr[-2] = s[0]
for i in range(1, t):
    arr[t - i - 1] = (arr[t - i] + pow(10, i, mod) * s[i]) % mod

from collections import Counter

arr = Counter(arr)

ans = sum((value - 1) * arr[i] // 2 for i, value in arr.items())
print(ans)
