n = int(input())
a = ""
while n != 0:
    if n % 10 == 4:
        a = a + "0"
    elif n % 10 == 7:
        a = a + "1"
    n = n // 10

a = a + "1"
m = int(a, 2)
m = m - 1
print(m)
    
