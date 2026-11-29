n = int(input())

sol = 2 * (n // 3)

if n % 3:
    sol += 1

print(sol)
