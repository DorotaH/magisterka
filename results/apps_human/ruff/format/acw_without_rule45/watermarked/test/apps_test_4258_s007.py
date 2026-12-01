a, b, t = map(int, input().split())

ans = sum(b for i in range(1, t + 1) if i % a == 0)
print(ans)
