N, a = input(), list(map(int, input().split()))

ans = [ai - 1 for ai in a]

print(sum(ans, 0))
