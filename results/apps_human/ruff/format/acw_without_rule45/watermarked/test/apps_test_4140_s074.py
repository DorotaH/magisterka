S = input()
N = len(S)

ans = 0
for i in range(1, N):
    if S[0] == "0":
        if i % 2 == 0 and S[i] == "1":
            ans += 1  # 奇数番目
        if i % 2 == 1 and S[i] == "0":
            ans += 1  # 偶数番目
    else:
        if i % 2 == 0 and S[i] == "0":
            ans += 1  # 奇数番目
        if i % 2 == 1 and S[i] == "1":
            ans += 1  # 偶数番目
print(ans)
