N = int(input())
P = map(int, input().split())
S = list()
for x, y in zip(P, range(1, 1 + N)):
    if y == x:
        S.append(y)

S.append("$")
L = len(S)

lake = list()
lake.append(S[0])
i = 1
a = 0
while L > i:
    if S[i] == "$":
        a += 1
    elif lake[0] + 1 != S[i]:
        a += 1
        lake = []
        lake.append(S[i])
    else:
        lake.append(S[i])
    i = i + 1
print(a)
