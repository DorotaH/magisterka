import math
import sys

input=sys.stdin.readline
def RD(): return  input().rstrip()
def F(): return  float(input().rstrip())
def I(): return  int(input().rstrip())
def MI(): return  map(int, input().split())
def MF(): return  map(float,input().split())
def LI(): return  list(map(int, input().split()))
def TI(): return  tuple(map(int, input().split()))
def LF(): return  list(map(float,input().split()))
def Init(H, W, num): return  [[num for  i in  range(W)] for  j in  range(H)]
    
    
def main():
    N, L = I(), sorted(LI())
    past = L[0]
    
    for  i in  L:
        past=math.gcd(i, past)
    print(past)


def __starting_point():
    main()
__starting_point()