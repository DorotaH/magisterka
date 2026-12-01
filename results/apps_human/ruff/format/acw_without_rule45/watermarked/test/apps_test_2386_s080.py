n = int(input())
a = list(map(int, input().split()))
b = [0] * n
for i in range(n):
    b[i] = a[i] - i
b.sort()
x = b[n // 2]
ans = sum(abs(b[i] - x) for i in range(n))
print(ans)
