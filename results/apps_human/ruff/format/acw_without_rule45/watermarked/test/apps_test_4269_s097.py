S = input()
ans = next(("Bad" for i in range(3) if S[i] == S[i + 1]), "Good")
print(ans)
