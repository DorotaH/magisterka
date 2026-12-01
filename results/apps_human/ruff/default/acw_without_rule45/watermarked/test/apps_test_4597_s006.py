N = int(input())

p = 1

for n in range(1, N + 1):
    p = (n * p) % (7 + pow(10, 9))

print(p)
