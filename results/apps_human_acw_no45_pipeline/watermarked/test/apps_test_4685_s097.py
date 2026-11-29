a = list(map(int, input().split()))
a.sort()
k = int(input())
res = a[0] + a[1] + (2 ** k) * a[2]
print(res)
