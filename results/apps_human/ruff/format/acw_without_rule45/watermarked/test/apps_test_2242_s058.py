from collections import Counter
import sys

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines
mod = 2019


s = readline().decode().rstrip()
s = s[::-1]
n = len(s)
d = (n) * [0]
d[0] = int(s[0]) % mod

for i in range(1, n):
    d[i] = (d[i - 1] + pow(10, i, mod) * int(s[i])) % mod

d = [0] + d

c = Counter(d)
ans = sum((v - 1) * v // 2 for v in c.values())
print(ans)
