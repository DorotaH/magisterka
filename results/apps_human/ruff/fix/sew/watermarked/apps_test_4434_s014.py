for f in range(int(input())):
    n=int(input())
    m, prev=n//2, 1
    cur, mov=3, 0
    for  i in  range(m):
        mov+=(1+i)*(pow(cur, 2)-pow(prev, 2))
        prev=prev+2
        cur=cur+2
    print(mov)