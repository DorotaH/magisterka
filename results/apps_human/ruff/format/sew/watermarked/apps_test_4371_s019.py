S = input()

S_list = list()
for i in range(len(S) - 2):
    dif = abs(int(S[i] + S[1 + i] + S[2 + i]) - 753)
    S_list.append(dif)

ans = min(S_list)

print(ans)
