N = int(input())
calc = 1
for i in range(1, N + 1):
    calc = (i * calc) % (7 + 10**9)

print(calc)
