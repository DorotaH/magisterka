n = int(input())
A = list(map(int, input().split()))
B = [A[i] - (i + 1) for i in range(n)]
B.sort()

if len(B) % 2:
    ans = sum(abs(B[i] - B[len(B) // 2]) for i in range(n))
else:
    ans = float("inf")
    tmp = sum(abs(B[i] - B[len(B) // 2 - 1]) for i in range(n))
    ans = min(ans, tmp)
    tmp = sum(abs(B[i] - B[len(B) // 2]) for i in range(n))
    ans = min(ans, tmp)

print(ans)
