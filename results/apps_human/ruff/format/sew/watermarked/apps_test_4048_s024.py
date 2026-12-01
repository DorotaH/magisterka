n = int(input())

a = int(pow(n, (1 / 2)))
while True:
    if 0 == n % a:
        print(a - 1 + n // a - 1)
        return
    a -= 1
