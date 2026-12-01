n, a = int(input()), list(map(int, input().split()))
e = 1_000_000
ans = max(min(x - 1, e - x) for x in a)
print(ans)
