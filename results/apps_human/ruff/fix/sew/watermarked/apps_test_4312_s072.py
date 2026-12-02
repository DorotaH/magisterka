def __starting_point():

    a,b,c,d=list(map(int,input().split()))

    while 1:
        if  c - b <= 0:
            #takahashi win
            print("Yes")
            break
        c -= b
        
        if  a - d <= 0:
            #aoki win
            print("No")
            break
        a -= d

__starting_point()
