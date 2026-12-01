S = input()
ans = next(("Bad" for i in range(len(S) - 1) if S[i] == S[i + 1]), "Good")
print(ans)
