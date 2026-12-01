S = input()

ls = ["WB", "BW"]

cnt = 0
i = 0 if S[0] == "W" else 1
for j in range(len(S) - 1):
    if i == 0 and S[j : 2 + j] == "WB":
        cnt += 1
        i = 1
    if i == 1 and S[j : 2 + j] == "BW":
        cnt += 1
        i = 0

print(cnt)
