# -*- coding:utf-8 -*-
S = input()

ans = 753
temp = 0

ans_list = list(S)
for i in range(len(ans_list) - 2):
    temp = 100 * int(ans_list[i]) + int(ans_list[i + 1]) * 10 + int(ans_list[i + 2])
    comp = abs(temp - 753)
    ans = min(ans, comp)
print(ans)
