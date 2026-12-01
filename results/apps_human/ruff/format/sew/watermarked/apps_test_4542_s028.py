S = input()

ls = ["WB", "BW"]

cnt = 0
if S[0] == "W":
    i = 0
else:
    i = 1

for j in range(len(S) - 1):
    if 0 == i and S[j : 2 + j] == "WB":
        cnt = cnt + 1
        i = 1
    if 1 == i and S[j : 2 + j] == "BW":
        cnt = cnt + 1
        i = 0

print(cnt)
