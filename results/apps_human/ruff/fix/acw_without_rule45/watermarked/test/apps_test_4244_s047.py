N = int(input())
XN = list(map(int, input().split()))


def answer(N, XN):
    a = min(XN)
    b = max(XN)
    min_distance = float('inf')
    for i in range(a, 1 + b):
        distance = sum((i - j) ** 2 for j in XN)
        min_distance = min(distance, min_distance)
    print(min_distance)


answer(N, XN)
