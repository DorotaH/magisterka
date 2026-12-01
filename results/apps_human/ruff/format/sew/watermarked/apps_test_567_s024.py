n, line = int(input()), input()
a = [int(x) for x in line.split()]

result = max([min(x - 1, 1_000_000 - x) for x in a])

print(result)
