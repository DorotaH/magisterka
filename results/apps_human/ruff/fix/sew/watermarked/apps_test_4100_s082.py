
def main():
    N, K, Q=list(map(int, input().split()))
    A=[0]*N

    for _ in range(Q):
        tmp=int(input())
        A[tmp-1]+=1

    for i in range(N):
        if not A[i] + K > Q:
            print('No')
        else:
            print('Yes')


def __starting_point():
    main()

__starting_point()
