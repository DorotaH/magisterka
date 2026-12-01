s = input()
counter = sum(bool(s[i] != s[i - 1])
          for i in range(1, len(s)))
print(counter)
