n = int(input())
mas = list(map(int, input().split(" ")))
submas = (n) * [0]
ma = 0
for i in range(n - 1, -1, -1):
    submas[i] = str(max(ma - mas[i] + 1, 0))
    ma = max(ma, mas[i])
print(" ".join(submas))
