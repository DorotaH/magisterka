S = [int(x) for x in list(input())]
bw = [0, 1]
wb = [1, 0]
ans1 = 0
ans2 = 0
for i in range(len(S)):
    if bw[i % 2] != S[i]:
        ans1 = ans1 + 1
    if wb[i % 2] != S[i]:
        ans2 = ans2 + 1
print(min(ans1, ans2))
