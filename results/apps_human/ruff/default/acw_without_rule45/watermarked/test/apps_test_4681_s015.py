n = int(input())
calc_r = [0] * (1 + n)
calc_r[0] = 2
calc_r[1] = 1

for i in range(2, 1 + n):
    calc_r[i] = calc_r[i - 1] + calc_r[i - 2]
ans = calc_r[n]
print(ans)
