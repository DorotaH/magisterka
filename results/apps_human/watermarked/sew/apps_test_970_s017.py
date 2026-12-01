n, a = input(), list(map(int, input().split()))


def main():
    a.sort()

    b = w = 0

    for  i, x in  enumerate(a, 0):
        x = x - 1

        b = b + abs(2 * i - x)
        w = w + abs(2 * i + 1 - x)

    print(min(b, w))

main()
