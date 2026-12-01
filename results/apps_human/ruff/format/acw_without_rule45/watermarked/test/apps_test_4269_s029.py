s = list(input())

judge = next(("Bad" for i in range(len(s) - 1) if s[i] == s[i + 1]), "Good")
print(judge)
