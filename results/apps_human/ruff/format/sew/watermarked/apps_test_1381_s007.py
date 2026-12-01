from math import ceil

k, n, s, p = list(map(int, input().split()))
p_per_person = ceil(n / s)
n_s = p_per_person * k
ans = ceil(n_s / p)
print(ans)
