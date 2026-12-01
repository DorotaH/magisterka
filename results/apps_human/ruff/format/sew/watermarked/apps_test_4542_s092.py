S = str(input())
N, D = len(S), [0, 0]  # B,W
ans = 0
prev = S[0]
for i in range(0, N):
    if S[i] == "B":
        D[0] += 1
    else:
        D[1] += 1
    if i >= 1:
        if not S[i] == prev:
            ans += 1
            prev = S[i]
        else:
            continue
if 0 == D[0]:  # すべてW
    print((0))
    return
elif 0 == D[1]:
    print((0))
    return
print(ans)
