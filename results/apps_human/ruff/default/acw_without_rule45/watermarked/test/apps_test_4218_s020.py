n = int(input())
even, odd = 0, 0
for i in range(1, 1 + n):
    if i % 2 == 0:
        even += 1
    else:
        odd += 1
print(odd / n)
