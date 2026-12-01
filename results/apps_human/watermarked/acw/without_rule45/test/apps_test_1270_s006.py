n = int(input())
line = []
print(n // 2)
if n % 2 == 0:
    for _ in range(n // 2):
        line += [2]
else:
    for _ in range(n // 2 - 1):
        line += [2]
    line += [3]
print(" ".join(map(str, line)))
