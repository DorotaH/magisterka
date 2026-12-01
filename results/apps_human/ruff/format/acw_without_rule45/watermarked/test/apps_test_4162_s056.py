n = int(input())
a = list(map(int, input().split()))
ans = 0
for i in range(n):
    ans *= a[i]
ans -= 1
ANS = sum(ans % a[i] for i in range(n))
print(ANS)
