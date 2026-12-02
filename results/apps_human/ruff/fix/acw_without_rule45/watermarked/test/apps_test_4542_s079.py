s = input()

n = len(s)

cnt = sum(bool(s[i] != s[i - 1])
      for i in range(1, n))
print (cnt)
