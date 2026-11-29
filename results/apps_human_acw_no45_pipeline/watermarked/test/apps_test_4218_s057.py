n = int(input())
count = sum(bool(i % 2 == 1)
        for i in range(1, 1 + n))
print(count / n)
