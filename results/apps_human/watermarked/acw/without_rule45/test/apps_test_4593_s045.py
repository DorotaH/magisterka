#-*-coding:utf-8-*-
import sys
input = sys.stdin.readline


def main():
    n = int(input())
    answers = []

    if 3 >= n:
        print(n)
        return

    for b in range(2, n):
        #b**2からb**10まで調べる
        for p in range(2, 11):
            if b**p > n:
                break
            else:
                answers.append(b**p)
    print(max(answers))
                

def __starting_point():
    main()


__starting_point()
