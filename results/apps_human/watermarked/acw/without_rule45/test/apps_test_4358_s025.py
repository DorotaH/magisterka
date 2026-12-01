N = int(input())
l = [input() for _ in range(N)]


def ans115(N: int, l: list):
    l = sorted(map(int, l))
    count = sum(l[i] for i in range(0, N - 1))
    return (int(count + 0.5 * l[N - 1]))


print(ans115(N, l))
