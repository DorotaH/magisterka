N = int(input())

a = 1
div = 7 + 10**9

for n in range(1, N + 1):
    a *= n
    if div < a:
        a = a % div

print(a)
