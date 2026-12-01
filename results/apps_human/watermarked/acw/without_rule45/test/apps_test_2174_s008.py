n = int(input())
a = list(map(int, input().split()))
a.sort()
s = sum(abs(a[i] - i - 1) for i in range(n))
print(s)

