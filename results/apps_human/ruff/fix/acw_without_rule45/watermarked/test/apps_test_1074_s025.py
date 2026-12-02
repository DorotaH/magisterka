a = str(oct(int(input())))
ans = sum(bool(elem == str(1))
      for elem in a)
print(ans)
