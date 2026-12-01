input()
n = [int(x) for x in input().split()]
result = []
max = -1

for i in range(len(n) - 1, -1, -1):
    if not n[i] <= max:
        max = n[i]
        result.append(0)
    else:
        result.append(max - n[i] + 1)

for i in range(len(result) - 1, -1, -1):
    print(result[i], end = ' ')
print()