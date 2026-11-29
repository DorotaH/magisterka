c = []
a = [int(input()) for _ in range(5)]
b = [i % 10 for i in a]
for i in b:
  c.append((10 - i) % 10)
d = max(c)
print((sum(c) + sum(a) - d))
  
