n = int(input())
data = [0] * 87
data[0] = 2
data[1] = 1
if 2 <= n:
    for i in range(2, 1 + n):
        data[i] = data[i - 2] + data[i - 1]
print(data[n])
