# coding: utf-8
n = int(input())
a = [int(i) for i in input().split()]
a.sort()
ans = sum(abs(a[i - 1] - i) for i in range(1, 1 + n))
print(ans)
