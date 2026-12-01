A, B, T = map(int, input().split())

ans = sum(B for i in range(1, 21) if i * A < T + 0.5)
print(ans)
