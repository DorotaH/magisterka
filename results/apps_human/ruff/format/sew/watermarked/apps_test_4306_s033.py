A, B, C, D = list(map(int, input().split()))

mint, maxt = max(A, C), min(B, D)

dt = max(0, maxt - mint)
print(dt)
