s = str(input())
ans = 700 + sum(100 for i in range(3) if s[i] == "o")
print(ans)
