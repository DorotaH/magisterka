t = int(input())
for _ in range(t):
    n, x = list(map(int, input().split()))
    A = list(map(int, input().split()))
    odd = 0
    even = 0
    for i in range(n):
        if A[i] % 2 == 1:
            odd += 1
        else:
            even += 1
    flag = any(j % 2 == 1 and odd >= j and even >= (x - j) for j in range(1 + x))
    if flag:
        print('Yes')
    else:
        print('No')
