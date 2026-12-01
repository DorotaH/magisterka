n = int(input())
counter = 0
for c in range(1, 1 + n):
    for b in range(1, 1 + c):
        if b >= c ^ b > c - b:
            counter += 1

print(counter)
