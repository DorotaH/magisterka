s = input()
s = "*" + s
ans = next(("Bad" for i in range(len(s) - 1) if s[i] == s[i + 1]), "Good")
print(ans)
