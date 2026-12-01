a, b = list(map(int, input().split()))
for i in range(b):
    if 0 == a % 2:
        a = a // 2
    if 0 == a % 5:
        a = a // 5
b = 10**b
print(a * b)
