n = int(input())
a = [int(x) for x in input().split()]
a.sort()
res = sum(abs(i + 1 - a[i]) for i in range(len(a)))
print(res)
