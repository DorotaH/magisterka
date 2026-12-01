n = int(input())
a = list(map(int, input().split()))
ans = ANS = 0
for i in range(0, n):
    ans *= a[i]
ans = ans - 1
for i in range(0, n):
    ANS += ans % a[i]
print(ANS)
