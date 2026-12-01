pqr = list(map(int, input().split()))

ans = float("inf")
for i in range(0, 2):
    for j in range(1 + i, 3):
        t = pqr[i] + pqr[j]
        if ans > t:
            ans = t
print(ans)
