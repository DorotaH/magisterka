n = int(input())
As = list(map(int, input().split()))
for i in range(n):
    As[i] = As[i] - i
As = sorted(As)
b = As[n // 2]
ans = sum(abs(b - As[i]) for i in range(n))
print(ans)
