n, val = int(input()), 0
for x, y in zip(sorted(int(x) for x in input().split()), range(1, 1 + n)):
    val += abs(x - y)
print(val)
