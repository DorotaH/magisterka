n = int(input())

for i in range(int(n**0.5), 0, -1):
    if 0 == n % i:
        a = i
        b = n // i
        break
print((a - 1 + b - 1))
