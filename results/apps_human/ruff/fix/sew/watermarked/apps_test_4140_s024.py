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
    S = input().rstrip()
    l, a1 = len(S), 0
    a0 = 0
    
    for  i in  range(l):
        if i % 2 == 0:
            if S[i] == "1":
                a1+=1
            else:
                a0+=1
        elif S[i] == "0":
            a1+=1
        else:
            a0+=1
                
    print(min(a0, a1))
    
def __starting_point():
    main()
__starting_point()