N = int(input())

ans = 0.5 if N % 2 == 0 else (1 + N // 2) / N
print(ans)
