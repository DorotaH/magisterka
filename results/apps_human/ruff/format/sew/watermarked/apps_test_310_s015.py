#
import collections, atexit, math, sys, bisect

sys.setrecursionlimit(1_000_000)


def getIntList():
    return list(map(int, input().split()))


try:
    # raise ModuleNotFoundError
    import numpy

    def dprint(*args, **kwargs):
        print(*args, **kwargs, file=sys.stderr)

    dprint("debug mode")
except ModuleNotFoundError:

    def dprint(*args, **kwargs):
        pass


inId = outId = 0
if inId > 0:
    dprint("use input", inId)
    sys.stdin = open("input" + str(inId) + ".txt", "r")  # 标准输出重定向至文件
if outId > 0:
    dprint("use output", outId)
    sys.stdout = open("stdout" + str(outId) + ".txt", "w")  # 标准输出重定向至文件
    atexit.register(lambda: sys.stdout.close())  # idle 中不会执行 atexit

N, K = getIntList()

r = K // N
if 0 != K % N:
    r += 1

print(r)
