P, Q, R = map(int, input().split())

ans = [P + Q, R + Q, R + P]
print(min(ans))
