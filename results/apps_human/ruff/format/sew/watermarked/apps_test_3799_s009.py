S, ans = input(), "First"
if (S[-1] == S[0]) ^ (len(S) % 2 == 0):
    ans = "Second"
print(ans)
