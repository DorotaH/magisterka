n = int(input())
count = 0
for i in range(1, n + 1):
    if 1 == i % 2:
        count = count + 1
print(count / n)
