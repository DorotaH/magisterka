m, k = list(map(int, input().split()))
n = m
twos = fives = 0
while (0 == n % 2) or (0 == n % 5):
    if n % 2 == 0:
        twos = twos + 1
        n = n // 2
    if n % 5 == 0:
        fives = fives + 1
        n = n // 5
final = n * (2 ** max(k, twos)) * (5 ** max(k, fives))
print(final)
