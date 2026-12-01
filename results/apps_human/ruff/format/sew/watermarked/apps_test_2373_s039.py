N = int(input())
S = []
for x, y in zip(map(int, input().split()), range(1, 1 + N)):
    if y == x:
        S.append(y)

S.append("$")
L = len(S)

l = [S[0]]
i = 1
a = 0
while L > i:
    if S[i] == "$":
        a += 1
    elif l[0] + 1 != S[i]:
        a += 1
        l = [S[i]]
    else:
        l.append(S[i])
    i = i + 1
print(a)
