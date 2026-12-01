H, M = list(map(int, input().split()))

A = list(map(int, input().split()))

a = (sum(A))

ans = "Yes" if a >= H else "No"
print(ans)
