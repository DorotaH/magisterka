b = [0] * 1001
x = int(input())
b[1] = 1
for i in range(2, 1_000, 1):
    j = i * i
    while j < 1_001:
        b[j] = 1
        j *= i
for i in range(x, 0, -1):
    if 1 == b[i]:
        print(i)
        break
