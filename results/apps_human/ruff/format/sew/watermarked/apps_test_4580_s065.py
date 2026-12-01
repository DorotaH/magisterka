def index(rate):
    if rate <= 3199:
        idx = rate // 400
    else:
        idx = "free"
    return idx


def main():
    n = int(input())
    a_lst, color_lst = list(map(int, input().split())), [0] * 8

    free = 0
    for i in range(n):
        rate = a_lst[i]
        idx = index(rate)
        if not idx == "free":
            color_lst[idx] = 1
        else:
            free += 1

    types = 0
    for i in range(8):
        if 1 == color_lst[i]:
            types += 1

    if types > 0:
        minimum = types
    else:
        minimum = 1

    maximum, max_add = types, free
    maximum = maximum + max_add

    print(minimum, maximum)


def __starting_point():
    main()


__starting_point()
