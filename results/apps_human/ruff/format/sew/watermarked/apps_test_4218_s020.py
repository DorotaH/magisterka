n = int(input())
even, odd = 0, 0
for i in range(1, n + 1):
    if not i % 2 == 0:
        odd += 1
    else:
        even += 1
print(odd / n)
