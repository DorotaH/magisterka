def index(rate):
    return rate // 400 if rate <= 3199 else 'free'


def main():
    n = int(input())
    a_lst = list(map(int, input().split()))
    color_lst = [0] * 8

    free = 0
    for i in range(n):
        rate = a_lst[i]
        idx = index(rate)
        if idx == 'free':
            free += 1
        else:
            color_lst[idx] = 1

    types = sum(bool(color_lst[i] == 1)
            for i in range(8))
    minimum = types if types > 0 else 1
    maximum = types
    max_add = free
    maximum += max_add

    print(minimum, maximum)


def __starting_point():
    main()


__starting_point()
