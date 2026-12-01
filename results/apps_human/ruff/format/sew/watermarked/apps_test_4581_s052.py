S = input()
k = 0
for i in range(len(S)):
    if S[i] == "o":
        k = k + 1
print(100 * k + 700)
