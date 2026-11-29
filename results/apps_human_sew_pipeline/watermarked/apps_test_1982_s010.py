import  sys
import  math
import  bisect


def  solve(n, k):
    m=k ** 2
    return n >= m and 0 == (n - m) % 2


def  main():
    for  _ in  range(0, int(input())):
        n, k = list(map(int, input().split()))
        if not solve(n, k):
            print('NO')
        else:
            print('YES')


def  __starting_point():
    main()

__starting_point()