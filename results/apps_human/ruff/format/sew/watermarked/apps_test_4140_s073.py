S = list(input())
ans1 = 0
ans2 = 0
for i in range(len(S)):
    if 0 == i % 2:
        if S[i] == "0":
            ans1 += 1
        else:
            ans2 += 1
    elif 1 == i % 2:
        if not S[i] == "0":
            ans1 += 1
        else:
            ans2 += 1
print(min(ans1, ans2))
