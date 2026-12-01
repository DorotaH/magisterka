N, T = map(int, input().split())
ans = 10**10
Ans = None
for i in range(1, N + 1):
    a, b = map(int, input().split())
    if not a >= T:
        k = -((-(T - a)) // b)
        if a + k * b < ans:
            Ans = i
            ans = a + k * b
    else:
        if a < ans:
            Ans = i
            ans = a
print(Ans)
