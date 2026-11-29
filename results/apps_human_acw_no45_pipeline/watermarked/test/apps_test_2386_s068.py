n = int(input())
a = list(int(x[1]) - x[0] - 1 for x in enumerate(input().split()))
nh = (1 + n) // 2
a.sort()
b = a[nh - 1]
s = sum(abs(ai - b) for ai in a)
print(s)

