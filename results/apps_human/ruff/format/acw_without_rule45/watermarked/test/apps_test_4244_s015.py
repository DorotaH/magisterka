n = int(input())
x = list(map(int, input().split()))

x_max = max(x)
x_min = min(x)
hp_min = 100 * 10000

for p in range(x_min, x_max + 1):
    hp = sum((x_i - p) ** 2 for x_i in x)
    if hp < hp_min:
        hp_min = hp

print(hp_min)
