P, Q, R = map(int, input().split())

sums = [P + Q, R + Q, R + Q, R + P, R + P, P + Q]

print(min(sums))
