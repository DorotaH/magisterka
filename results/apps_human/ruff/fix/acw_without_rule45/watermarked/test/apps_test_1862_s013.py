#!/usr/bin/env python3

N = int(input())
s = set()
v = list(map(int, input().split()))
ans = 0

for i in range(2 * N):
  if v[i] in s:
    s.remove(v[i])
  else:
    s.add(v[i])
  ans = max(ans, len(s))

print(ans)
