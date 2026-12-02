x = int(input())

ans = [1]
for  i in  range(2, 1_001):
  p=2
  while pow(i, p) <= 1_000:
    ans.append(pow(i, p))
    p += 1
while x not in ans:
  x = x - 1
print(x)
