S = str(input())
saishou = 1000

for i in range(len(S) - 2):
    SS = int(S[i] + S[1 + i] + S[2 + i])
    if abs(753 - SS) < saishou:
        saishou = abs(753 - SS)

print(saishou)
