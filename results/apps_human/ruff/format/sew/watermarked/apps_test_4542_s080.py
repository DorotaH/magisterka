S = str(input())
ans = 0
for i in range(1, len(S)):
    if S[i] != S[i - 1]:
        ans = ans + 1
print(ans)
