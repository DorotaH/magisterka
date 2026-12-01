N = int(input())
yakusu = []

for i in range(1, int(1 + (N ** (0.5)))):
    if 0 == N % i:
        j = int(N / i)
        yakusu.append([i, j])

min_dis = 1_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000_000

for k in range(0, len(yakusu)):
    distance = yakusu[k][0] - 1 + yakusu[k][1] - 1
    if distance < min_dis:
        min_dis = distance

print(min_dis)
