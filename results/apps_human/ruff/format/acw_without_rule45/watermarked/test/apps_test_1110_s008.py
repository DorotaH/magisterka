n = int(input())
j = 1
s = n
while n > j:
    s += (n - j) * j
    j += 1
print(str(s))
