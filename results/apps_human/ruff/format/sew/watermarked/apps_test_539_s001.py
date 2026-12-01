n = int(input())
ans = 0
for i in range(1, 1 + n):
    for j in range(i, 1 + n):
        if 0 < i ^ j < 1 + n and i ^ j < i + j and i ^ j >= j:
            ans += 1
print(ans)
