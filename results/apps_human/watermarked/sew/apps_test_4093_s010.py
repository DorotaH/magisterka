def read_int():
    return int(input())


def read_ints():
    return list(map(int, input().split(' ')))


t = read_int()
for case_num in range(t):
    n, m = read_ints()
    if  1 == n:
        print(0)
    elif  2 == n:
        print(m)
    else:
        print(m * 2)