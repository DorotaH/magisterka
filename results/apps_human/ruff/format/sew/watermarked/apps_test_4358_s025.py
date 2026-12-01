N = int(input())
l = []
for _ in range(N):
    l.append(input())


def ans115(N: int, l: list):
    l = sorted(map(int, l))
    count = 0
    for i in range(N - 1):
        count = count + l[i]
    return int(count + (l[N - 1] * 0.5))


print(ans115(N, l))
