n = int(input())
count = sum(1 if (i % 2 == 0) else 0 for i in range(n))
print(count / n)
