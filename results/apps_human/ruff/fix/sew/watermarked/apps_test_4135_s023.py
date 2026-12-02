n = int(input())
a = input()
d = list()
for i in range(2,1+n):
    if  n % i == 0:
        d.append(i)
for i in d:
    j=a[:i]
    j=j[::-1]
  #  print(j)
    a=j+a[i:]
print(a)