from sys import stdin, stdout # only need for big input


def get_level(n):
    return min( n // 400, 8)


def solve():
    n = int(input())
    a = list(map(int, input().split()))
    level_num = dict()
    for i in range(9):
        level_num[i] = 0

    for contestant in a:
        lvl = get_level(contestant)
        level_num[lvl] += 1

    min_num = sum(bool(value > 0 and lvl < 8)
              for lvl, value in level_num.items())
    max_num = level_num[8] + min_num
    min_num = max(min_num, 1)
    print(min_num, max_num)
        


    

def main():
    solve()


def __starting_point():
    main()


__starting_point()
