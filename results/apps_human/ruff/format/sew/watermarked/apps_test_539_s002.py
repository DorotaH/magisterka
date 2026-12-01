n = int(input().strip())

total = 0
for c in range(1, 1 + n):
    for b in range((1 + c) // 2, c):
        a = c ^ b
        if b > a and n >= a and a + b > c:
            total += 1

print(total)
