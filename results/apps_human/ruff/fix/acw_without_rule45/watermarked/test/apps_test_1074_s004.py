n = oct(int(input()))
ans = sum(bool(c == '1')
      for c in n)
print(ans)
