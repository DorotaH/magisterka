

def main():
    num = list(map(int, input().split()))
    num.sort(reverse=True)
    print(num[0] * 10 + num[1] + num[2])


def __starting_point():
    main()


__starting_point()
