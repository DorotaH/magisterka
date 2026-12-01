N, M = list(map(int, input().split()))
A_list = ["A_" + str(i) for i in range(1, M + 1)]
A_list = list(map(int, input().split()))

answer = N - sum(A_list, 0)

if not answer >= 0:
    print((-1))
else:
    print(answer)
