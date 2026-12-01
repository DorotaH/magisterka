S = input()
ans = 1000
for i in range(len(S) - 2):
    s = int(S[i : 3 + i])
    ans = min(ans, abs(753 - s))
print(ans)
