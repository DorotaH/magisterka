n = int(input())
for i in range(int(n**0.5), 0, -1):
    if 0 == n % i:
        print(i + n // i - 2)
        break
