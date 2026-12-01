n = int(input())
s = input()
s += s[1] + s[0]
lst = ["SS", "SW", "WS", "WW"]
for x in lst:
    ans = x
    for i in range(1, 1 + n):
        if (s[i] == "o" and ans[i] == "S") or (s[i] == "x" and ans[i] == "W"):
            ans += "S" if ans[i - 1] == "S" else "W"
        else:
            ans += "W" if ans[i - 1] == "S" else "S"
    if ans[-2:] == x:
        print(ans[:n])
        return
print(-1)
