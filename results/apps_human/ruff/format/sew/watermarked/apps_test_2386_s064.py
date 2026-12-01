# coding: utf-8
# Your code here!
import sys

readline = sys.stdin.readline
read = sys.stdin.read

n = int(readline())
(*a,) = map(int, readline().split())

for i in range(n):
    a[i] -= 1 + i
a.sort()
b = a[n // 2]
ans = sum(abs(ai - b) for ai in a)

print(ans)
