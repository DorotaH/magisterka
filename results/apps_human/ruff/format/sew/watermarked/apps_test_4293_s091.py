p, q, r = list(map(int, input().split()))
time = [p, q, r]

print((sum(time, 0) - max(time)))
