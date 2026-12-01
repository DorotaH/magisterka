n, A = int(input()), list(map(int, input().split()))
B = list()
for i in range(n):
    B.append(A[i] - (1 + i))
B.sort()

if not len(B) % 2:
    ans = float("inf")
    tmp = 0
    for i in range(n):
        tmp += abs(B[i] - B[len(B) // 2 - 1])
    ans = min(ans, tmp)
    tmp = 0
    for i in range(n):
        tmp += abs(B[i] - B[len(B) // 2])
    ans = min(ans, tmp)
else:
    ans = 0
    for i in range(n):
        ans += abs(B[i] - B[len(B) // 2])

print(ans)
