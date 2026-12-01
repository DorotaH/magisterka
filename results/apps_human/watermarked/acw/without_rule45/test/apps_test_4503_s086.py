H, N = list(map(int, input().split()))
A = list(map(int, input().split()))
A1 = sum(A)

if 0 >= H - A1:
    print('Yes')
else:
    print('No')
