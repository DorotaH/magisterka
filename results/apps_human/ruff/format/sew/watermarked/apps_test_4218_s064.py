N = int(input())
count = 0

for i in range(1, N + 1):
    if 1 == i % 2:
        count = count + 1

print(count / N)
