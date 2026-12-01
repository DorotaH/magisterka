N = int(input())
MAX = 10**6
table = [0] * (MAX + 1)
for x in map(int, input().split()):
    table[x] += 1
for i in range(0, MAX + 1):
    if table[i]:
        for j in range(2 * i if 1 == table[i] else i, 1 + MAX, i):
            table[j] = 0
print(sum(table, 0))
