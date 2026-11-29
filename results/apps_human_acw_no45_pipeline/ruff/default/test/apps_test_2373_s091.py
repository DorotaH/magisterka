N = int(input())
P = map(int, input().split())
S = [y for x, y in zip(P, range(1, N + 1)) if x == y]
S.append("$")
L = len(S)

lake = [S[0]]
i = 1
a = 0
while i < L:
    if S[i] == "$":
        a += 1
    elif 1 + lake[0] != S[i]:
        a += 1
        lake = [S[i]]
    else:
        lake.append(S[i])
    i += 1
print(a)
