s = input()
ans = sum(bool(i == "1")
      for i in s)
print(ans)
