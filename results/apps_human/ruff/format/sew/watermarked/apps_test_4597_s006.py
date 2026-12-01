N = int(input())

p = 1

for n in range(1, N + 1):
    p = (p * n) % (7 + pow(10, 9))

print(p)
