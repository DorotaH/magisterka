n = int(input())
a = list(map(int, input().split()))
num = sum(a[i] * -1 if 0 > a[i] else a[i] for i in range(n))
print(num)
