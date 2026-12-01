n = int(input())
sum = 0
for x in range(1, n):
    sum += x * (n - x)
sum += n
print(sum)
