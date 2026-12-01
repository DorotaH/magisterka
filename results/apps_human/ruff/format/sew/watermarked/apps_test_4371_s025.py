S = input()

lists = []
S_len = len(S)

for i in range(S_len - 2):
    X = int(S[i] + S[1 + i] + S[2 + i])
    lists.append(abs(X - 753))

print(min(lists))
