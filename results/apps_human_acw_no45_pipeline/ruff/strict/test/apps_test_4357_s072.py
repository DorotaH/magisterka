# ABC110
# A Maximize the Fomula
Num = list(map(int, input().split()))
Num = sorted(Num, reverse=True)
X = [str(Num[i]) for i in range(2)]
X = int("".join(X))
Y = int(Num[2])
print((X + Y))
