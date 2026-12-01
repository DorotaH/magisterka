s = input()
n = len(s)

a = ""

for x in range(n):
  a = a + "1" if x % 2 == 0 else a + "0"
count = sum(bool(s[y] != a[y])
        for y in range(n))
print((min(count, n - count)))
    
