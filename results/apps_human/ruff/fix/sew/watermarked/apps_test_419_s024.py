n = int(input(), 2)
a = [1]
for i in range(200):
  a.append(4 * a[-1])
for i in range(200):
  if  n <= a[i]:
    print(i)
    break