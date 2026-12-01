# 79B
N = int(input())
data = [2, 1]
data.extend(data[i - 2] + data[i - 1] for i in range(2, N + 1))
print(data[N])
