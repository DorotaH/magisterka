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
    W, H, x, y = MI()
    ans = (W * H) / 2
    ans2 = 0
    if x == W / 2 and y == H / 2:
        ans2 = 1
    print(ans, ans2)


def __starting_point():
    main()


__starting_point()
