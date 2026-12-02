n, m = [int(x) for x in input().split()]
if (n != 1 and n & 1 and n // 2 < m) or (n != 1 and not n & 1 and m > n / 2):
    print(m - 1)
elif (n != 1 and n & 1) or n != 1:
    print(1 + m)
else:
    print(1)
    
