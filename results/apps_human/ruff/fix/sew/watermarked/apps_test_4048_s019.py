n = int(input())
a = -1
b = -1
for i in range(int(n ** 0.5), 0, -1):
  #print(i)
  if  n % i == 0:
    a = i
    b = n // i
    break
print(a + b - 2)