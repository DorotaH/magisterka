S = input()
a = 999
for i in range(len(S) - 2):
    X = int(S[i] + S[1 + i] + S[2 + i])
    if a > abs(X - 753):
        a = abs(X - 753)
print(a)
