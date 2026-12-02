S = input()

cnt1 = cnt2 = 0
for i in range(len(S)):
    if not i%2:
        if S[i] != "0":
            cnt1 += 1
        if S[i] != "1":
            cnt2 += 1
    else:
        if S[i] != "1":
            cnt1 += 1
        if S[i] != "0":
            cnt2 += 1
            
ans = min(cnt1, cnt2)
print(ans)