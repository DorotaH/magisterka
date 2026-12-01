p, q, r = list(map(int, input().split()))

a_c = q + p
a_b = q + r
b_c = r + p

minimum_time = min(a_c, a_b, b_c)

print(minimum_time)
