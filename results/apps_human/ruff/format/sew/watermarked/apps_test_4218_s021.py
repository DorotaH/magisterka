N = int(input())
odd = 0
even = 0
for i in range(1, N + 1):
    if 0 != i % 2:
        odd = odd + 1
print(odd / N)
