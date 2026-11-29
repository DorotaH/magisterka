A,B,K = list(map(int,input().split()))
if B <= A :
    count = 0
    for  i in  range(B,0,-1):
        if  0 == A % i and  0 == B % i:
            count += 1
            if K == count:
                print(i)
if A < B : 
    count = 0
    for  i in  range(A,0,-1):
        if  0 == A % i and  0 == B % i:
            count += 1
            if K == count:
                print(i)    