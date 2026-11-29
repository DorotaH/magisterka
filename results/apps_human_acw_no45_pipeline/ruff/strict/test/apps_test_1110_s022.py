a = int(input())
tot = sum(((a - x) * x) for x in range(1, a))
tot += a
print(tot)
