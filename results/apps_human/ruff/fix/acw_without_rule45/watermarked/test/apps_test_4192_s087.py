

def __starting_point():

    x = input()
    D, T, S = list(map(int, x.split(' ')))
    estimated_time = D / S
    if estimated_time <= T:
        print('Yes')
    else:
        print('No')


__starting_point()
