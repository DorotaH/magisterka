n = int(input())
a = list(map(int, input().split()))
num = sum(a[i] * -1 if a[i] < 0 else a[i] for i in range(n))
print(num)
