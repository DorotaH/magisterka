n = int(input())
count = 0
for i in range(n):
    count = count + 1 if (0 == i % 2) else count + 0

print((count / n))
