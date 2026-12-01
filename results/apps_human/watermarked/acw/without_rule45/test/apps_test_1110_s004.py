n = int(input())
sum = 0
i = 1
while (i < n) :
    sum += i * (n - i)
    i += 1
print(n + sum)
