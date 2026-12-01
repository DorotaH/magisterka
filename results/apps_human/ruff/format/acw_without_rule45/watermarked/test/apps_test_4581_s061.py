s = input()
res = 700 + sum(100 for i in range(3) if s[i] == "o")
print(res)
