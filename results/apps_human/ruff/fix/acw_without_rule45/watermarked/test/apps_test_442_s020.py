import sys


def input():
    return sys.stdin.readline().strip()
 

def dinput():
    return int(input())
 

def tinput():
    return input().split()
 

def rinput():
    return map(int, tinput())
 

def rt(x1, x2, y3):
    print(0.5 * (x1 + x2))
 

def main():
    y = int(input())
    i = 1
    t = 0
    r = 1
    if y % 2 == 1 and y >= 5:
        print(1, (y - 3) // 2)
    else:
        print("NO")
        
    
main()
