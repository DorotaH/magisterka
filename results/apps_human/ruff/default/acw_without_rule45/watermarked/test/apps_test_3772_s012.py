a, b = map(int, input().split())
val = 0
while 0 < b:
    a, b, val = b, a % b, val + a // b
print(val)
