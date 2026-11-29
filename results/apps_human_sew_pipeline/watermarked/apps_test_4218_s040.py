n = int(input())
count = 0
for i in range(n + 1):
    if  0 != i % 2:
        count = count + 1

print(float(count / n))