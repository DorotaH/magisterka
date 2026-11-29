N, K, Q = map(int, input().split(' '))
ls = [K for _ in range(N)]
for _ in range(Q):
    A = int(input())
    ls[A - 1] += 1
for i in ls:

    if 0 < i - Q:
        print('Yes')
    else:
        print('No')
