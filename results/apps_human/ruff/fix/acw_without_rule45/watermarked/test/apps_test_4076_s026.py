import math
import sys

input = sys.stdin.readline
def RD(): return input().rstrip()
def F(): return float(input().rstrip())
def I(): return int(input().rstrip())
def MI(): return map(int, input().split())
def MF(): return map(float, input().split())
def LI(): return list(map(int, input().split()))
def TI(): return tuple(map(int, input().split()))
def LF(): return list(map(float, input().split()))


def Init(H, W, num):
    return [[num for _ in range(W)] for _ in range(H)]
    
    
def main():
    A, B, H, M = MI()
    pai = math.pi
    h = M / 720 + H / 12
    m = M / 60
    angle = abs(h - m)
    if angle > 0.5:
        angle = 1 - angle

    res = B**2 + A**2 - 2 * A * B * math.cos(math.radians(360 * angle))
    print(math.sqrt(res))


def __starting_point():
    main()


__starting_point()
