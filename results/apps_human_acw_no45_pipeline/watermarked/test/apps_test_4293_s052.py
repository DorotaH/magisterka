

P, Q, R = list(map(int, input().split()))



abc = P + Q
acb = R + Q
bca = R + P
print((min(abc, acb, bca)))
