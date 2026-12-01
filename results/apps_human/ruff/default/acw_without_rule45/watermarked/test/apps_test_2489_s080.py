N = int(input())
MAX = 10**6
table = [0] * (1 + MAX)
for x in map(int, input().split()):
    table[x] += 1
for i in range(1 + MAX):
    if table[i]:
        for j in range(i * 2 if table[i] == 1 else i, 1 + MAX, i):
            table[j] = 0
print(sum(table))
