s = input()
if len(s) == 1:
    print(0)
else:
    cnt = sum(bool(s[i] != s[i + 1])
          for i in range(len(s) - 1))
    print(cnt)
