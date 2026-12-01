n = int(input())
count = sum(1 if (i % 2 == 0) else 0 for i in range(0, n))
print((count / n))
