P, Q, R = map(int, input().split())
print(min(P + Q, min(R + Q, R + P)))
