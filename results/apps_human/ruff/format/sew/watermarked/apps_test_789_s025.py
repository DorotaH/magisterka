n = int(input())
a = ""
while 0 != n:
    if n % 10 == 4:
        a = "0" + a
    elif 7 == n % 10:
        a = "1" + a
    n //= 10

a = "1" + a
m = int(a, 2)
m -= 1
print(m)
