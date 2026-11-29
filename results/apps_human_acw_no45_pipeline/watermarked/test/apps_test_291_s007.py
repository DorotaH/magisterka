n, m = input().split()
n, m = int(n) , int(m)
i = 0
while True:
       if m < n:
              break
       n = 3 * n
       m = 2 * m
       i += 1
print(i)
