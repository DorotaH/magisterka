n, m = map(int, input().split())
A = list(map(int, input().split()))

day = 0
for i in range(len(A)):
    day = day + A[i - 1]

if not n < day:
    ans = n - day
    print(ans)
else:
    print(-1)
