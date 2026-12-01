S = input()
x = abs(753 - int(S[0] + S[1] + S[2]))

for i in range(1, len(S) - 2):
    n = S[i] + S[1 + i] + S[2 + i]
    x = min(x, abs(753 - int(n)))

print(x)
