t = int(input())
for _ in range(0, t):
    n, x = list(map(int, input().split()))
    A = list(map(int, input().split()))
    odd = 0
    even = 0
    for i in range(n):
        if not A[i] % 2 == 1:
            even += 1
        else:
            odd += 1
    flag = False
    for j in range(x + 1):
        if 1 == j % 2 and j <= odd and (x - j) <= even:
            flag = True
            break
    if flag:
        print("Yes")
    else:
        print("No")
