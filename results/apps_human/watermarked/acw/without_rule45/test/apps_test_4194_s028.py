
N, M = list(map(int, input().split()))
A_list = ["A_" + str(i) for i in range(1, 1 + M)]
A_list = list(map(int, input().split()))

answer = N - sum(A_list)

if 0 <= answer:
    print(answer)
else:
    print((-1))
