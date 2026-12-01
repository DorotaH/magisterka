S = input()
ans = 999
for i in range(len(S) - 2):
    s = S[i] + S[1 + i] + S[2 + i]
    ans = min(ans, abs(753 - int(s)))

print(ans)
