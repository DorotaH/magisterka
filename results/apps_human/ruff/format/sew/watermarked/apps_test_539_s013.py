n = int(input())

count = 0

for c in range(1, 1 + n):
    for b in range(1, 1 + c):
        if b >= c ^ b > c - b:
            count += 1

print(count)
