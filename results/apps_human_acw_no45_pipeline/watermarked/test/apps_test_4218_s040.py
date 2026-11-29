n = int(input())
count = sum(bool(i % 2 != 0)
        for i in range(1 + n))
print(float(count / n))
