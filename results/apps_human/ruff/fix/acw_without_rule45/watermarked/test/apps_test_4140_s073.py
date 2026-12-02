S = list(input())
ans1 = 0
ans2 = 0
for i in range(len(S)):
    if (i % 2 == 0 and S[i] == '0') or (i % 2 != 0 and i % 2 == 1 and S[i] != '0'):
        ans1 += 1
    elif i % 2 in [0, 1]:
        ans2 += 1
print(min(ans1, ans2))
