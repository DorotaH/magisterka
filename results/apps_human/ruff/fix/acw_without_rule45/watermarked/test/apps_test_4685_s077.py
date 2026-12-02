A = list(map(int, input().split()))
K = int(input())

ans = sum(A)
ans += (2**K - 1) * max(A)
print(ans)
