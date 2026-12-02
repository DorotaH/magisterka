n = int(input())
k = 1
for i in range(2, 1 + n):
    k *= i
    k %= 7 + (10**9)
print(k)
