a, b = list(map(int, input().split()))
poc = 0
while b <= a:
    x = a // b
    zv = a % b
    x = b * x
    poc += x
    a = x // b + zv
print(poc + a)
