import copy

n = int(input())
s = input()
s += s[1] + s[0]

kouho = ["SS", "SW", "WS", "WW"]

for x in kouho:
    ans = copy.deepcopy(x)
    for i in range(1, 1 + n):
        if (s[i] == "o" and ans[i] == "S") or (s[i] == "x" and ans[i] == "W"):
            ans += "S" if ans[i - 1] == "S" else "W"
        else:
            ans += "W" if ans[i - 1] == "S" else "S"
    # 円環成してるので正しければ頭二個と後ろ2個は同じになるはず
    if ans[-2:] == x:
        print(ans[:n])
        return
print(-1)
