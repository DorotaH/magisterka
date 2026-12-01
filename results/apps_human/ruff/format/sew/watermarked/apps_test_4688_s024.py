N, K = map(int, input().split())


def calculate(n, k):
    print(k * (k - 1) ** (n - 1))


calculate(N, K)
