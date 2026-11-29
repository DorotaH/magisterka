x = int(input())

table = -~x * [False]
table[1] = True
for i in range(2, 32):
    j = i * i
    while x >= j:
        table[j] = True
        j *= i

print((max(i for i in range(1 + x) if table[i])))
