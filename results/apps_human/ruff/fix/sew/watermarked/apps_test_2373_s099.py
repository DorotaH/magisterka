def __starting_point():
    N, P = int(input()), list(map(int, input().split()))
    ans=0
    for  i in  range(N-1):
        if P[i] == 1+i:
            tmp = P[i]
            P[i] = P[1+i]
            P[1+i] = tmp
            ans += 1
    if  P[-1] == N:
        tmp = P[-1]
        P[-1] = P[-2]
        P[-2] = tmp
        ans = ans + 1
    print(ans)

__starting_point()
