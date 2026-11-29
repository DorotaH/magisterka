s = input()
ans = sum(bool(s[i] == "1")
      for i in range(3))
print(ans)
