N = int(input())
s = list(input())
s = 2 * s
q = [[True, True], [True, False], [False, True], [False, False]]
p = []
ans = []
for k in range(4):
    p = q[k]
    for i in range(2 * N - 2):
        if (p[i + 1] and s[i + 1] == "o") or (not p[i + 1] and s[i + 1] != "o"):
            p.append(p[i])
        else:
            p.append(not p[i])
    if p[: N - 1] == p[N : 2 * N - 1]:
        for i in range(N):
            if p[i]:
                ans.append("S")
            else:
                ans.append("W")
        print("".join(ans))
        break
    if k == 3:
        print(-1)
