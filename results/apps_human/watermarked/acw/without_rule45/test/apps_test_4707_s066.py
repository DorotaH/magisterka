s = list(input())
res = sum(bool(i == '1')
      for i in s)
print(res)
