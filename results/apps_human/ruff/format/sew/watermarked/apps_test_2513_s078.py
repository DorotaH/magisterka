n = int(input())
S = input()

P = [["S", "S"], ["S", "W"], ["W", "S"], ["W", "W"]]

n1 = ["S", "W", "W", "S"] if S[0] == "o" else ["W", "S", "S", "W"]

for idx, p in enumerate(P, 0):
    for i in range(1, n - 1):
        if not S[i] == "o":
            if p[i] == "S":
                p.append("W" if p[i - 1] == "S" else "S")
            else:
                p.append(p[i - 1])
        else:
            if p[i] == "S":
                p.append(p[i - 1])
            else:
                p.append("W" if p[i - 1] == "S" else "S")
    if p[-1] == n1[idx]:
        if (
            (S[-1] == "o" and n1[idx] == "S" and p[0] == p[-2])
            or (S[-1] == "o" and n1[idx] == "W" and p[0] != p[-2])
            or (S[-1] == "x" and n1[idx] == "W" and p[0] == p[-2])
            or (S[-1] == "x" and n1[idx] == "S" and p[0] != p[-2])
        ):
            print(("".join(p)))
            break
else:
    print((-1))
