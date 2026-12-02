s = input()

result = 10 ** 9
tmp = sum(bool((i & 1 and c == '0') or (not i & 1 and c == '1'))
      for i, c in enumerate(s))
result = min(result, tmp)
tmp = sum(bool((i & 1 and c == '1') or (not i & 1 and c == '0'))
      for i, c in enumerate(s))
result = min(result, tmp)
print(result)
