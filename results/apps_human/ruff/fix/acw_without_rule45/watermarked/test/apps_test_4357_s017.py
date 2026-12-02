
S = list(map(int, input().split()))
S.sort()
all = 0
all += (S[0] + S[2] * 10 + S[1])
print(all)
