import  math
import  collections
import  itertools


def  YesNo(Bool):
    if not (Bool):
        print("No")
    else:
        print("Yes")
    return


def  resolve():

    N = int(input())
    ans = ((N) * (N - 1))

    print((ans // 2))

resolve()
