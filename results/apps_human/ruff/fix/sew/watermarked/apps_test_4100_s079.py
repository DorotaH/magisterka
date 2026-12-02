
def  resolve():

    N,K,Q = list(map(int,input().split()))
    A, Aans=[0]*Q, [0]*N
    
    for i in range(Q):
        A[i] = int(input())
        Aans[A[i] - 1] += 1

    for i in range(N):
        if(K-Q+(Aans[i]) <= 0):
            print("No")
        else:
            print("Yes")
    
resolve()