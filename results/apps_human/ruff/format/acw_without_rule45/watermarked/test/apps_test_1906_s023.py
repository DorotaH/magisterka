M = 2 * 3 * 5 * 7
v = [0] * M
for i in range(1, M):
    v[i] = bool(i % 2 and i % 3 and i % 5 and i % 7) + v[i - 1]
n = int(input())
print(v[-1] * n // M + v[n % M])
