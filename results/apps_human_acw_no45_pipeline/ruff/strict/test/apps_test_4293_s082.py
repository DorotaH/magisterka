p, q, r = map(int, input().split())

sum = 3 * [10**4]
sum[0] = q + p
sum[1] = r + p
sum[2] = q + r
print(min(sum))
