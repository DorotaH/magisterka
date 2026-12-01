n = int(input())
As = list(map(int, input().split()))
for i in range(0, n):
    As[i] = As[i] - i
As = sorted(As)
b1 = As[n // 2]
b2 = As[(n - 1) // 2] if n % 2 == 0 else As[n // 2]
ans1 = ans2 = 0
for i in range(0, n):
    ans1 += abs(b1 - As[i])
    ans2 += abs(b2 - As[i])
print(min(ans1, ans2))
