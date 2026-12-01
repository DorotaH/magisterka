a, b = list(map(int, input().split()))
n = 0
while not (0 == a or 0 == b):
    if a > b:
        n += a // b
        a = a % b
    else:
        n += b // a
        b = b % a
print(n)
