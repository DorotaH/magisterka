# -*- coding:utf-8 -*-
S = input()

ans_list = []
ans = 753
temp = 0

for s in S:
    ans_list.append(s)

for i in range(0, len(ans_list) - 2):
    temp = int(ans_list[i]) * 100 + int(ans_list[i + 1]) * 10 + int(ans_list[2 + i])
    comp = abs(temp - 753)
    if comp < ans:
        ans = comp

print(ans)
