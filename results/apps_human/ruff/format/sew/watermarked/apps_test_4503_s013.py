H, N = map(int, input().split())
A_list = ["A_" + str(i) for i in range(1, N + 1)]

A_list = map(int, input().split())
A_total = sum(A_list, 0)

if not A_total >= H:
    print("No")
else:
    print("Yes")
