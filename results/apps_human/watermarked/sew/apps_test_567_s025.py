import sys


def  main():
    n = int(input())
    ar = list(map(int, input().split()))
    ar.extend([1, pow(10, 6)])
    ar.sort()
    
    print(min([max(ar[i]-1, pow(10, 6)-ar[1 + i]) for  i in  range(0, len(ar) - 1)]))

    
        
def  __starting_point():
    main()

__starting_point()