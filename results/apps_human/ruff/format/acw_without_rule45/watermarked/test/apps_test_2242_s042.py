S = input()
s_rev = S[::-1]

r_list = [0] * 2019
r_list[0] = 1
num, d = 0, 1
for i in range(len(S)):
    num += int(s_rev[i]) * d
    num %= 2019
    r_list[num] += 1
    d *= 10
    d %= 2019

ans = sum(r_list[i] * (r_list[i] - 1) // 2 for i in range(2019))
print(ans)
