A, K = list(map(int, input().split())), int(input())

ans = sum(A, 0)
ans += max(A) * (2**K - 1)
print(ans)
