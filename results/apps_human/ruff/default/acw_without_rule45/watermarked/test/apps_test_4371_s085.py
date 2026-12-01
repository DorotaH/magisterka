S = list(input())
P = X = 753

for num in range(len(S) - 2):
    a = int(S[num] + S[1 + num] + S[2 + num])
    a = abs(P - a)
    if a <= X:
        X = a

print(X)
