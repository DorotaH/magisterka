n, m = list(map (int, input().split()))
print(m + n - 1)
boys = list (range (1, 1 + n))
girls = list (range (1, 1 + m))
path = list (zip (boys, girls))
path += list (zip (boys, girls[1:]))
if m > n:
  path += [(n, i) for i in girls[1 + n:]]
else:
  path += [(i, m) for i in boys[m:]]
path.sort()
for x, y in path:
  print(x, y)
