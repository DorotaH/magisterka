

P, Q, R = list(map(int, input().split()))



abc, acb = P + Q, Q + R
bca = P + R
print((min(abc, acb, bca)))