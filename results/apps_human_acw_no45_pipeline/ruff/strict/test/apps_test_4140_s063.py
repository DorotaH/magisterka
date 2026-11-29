S = input()
total = 0
s = [int(S[i]) for i in range(len(S))]
for i in range(0, len(s) - 1):
    if s[i] == s[i + 1]:
        total += 1
        s[i + 1] = abs(1 - s[i])
print(total)
