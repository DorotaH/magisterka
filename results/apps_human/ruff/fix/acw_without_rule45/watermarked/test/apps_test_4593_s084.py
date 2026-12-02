import math

X = int(input())

ls = []
for i in range(2, math.floor(math.sqrt(X)) + 1):
  ls.extend(i ** j for j in range(2, 10) if i ** j <= X)
print(max(ls) if ls else 1)
