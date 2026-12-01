a, k = list(map(int, input().split())), int(input())
a.sort()
a[2] = a[2] * (2**k)
print(sum(a, 0))
