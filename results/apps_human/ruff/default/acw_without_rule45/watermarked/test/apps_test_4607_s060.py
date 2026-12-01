a, b = list(map(int, input().split()))

ans = a if a <= b else a - 1
print(ans)
