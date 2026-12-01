import math


def main():
    n, t = list(map(int, input().split()))
    buses, min_ans = [], float("inf")
    index = -1
    for i in range(0, n):
        s, d = list(map(int, input().split()))
        k = 0 if s >= t else math.ceil((t - s) / d)
        wait = s + k * d
        ans = wait - t
        if min_ans > ans:
            min_ans, index = ans, i + 1

    print(index)


main()
