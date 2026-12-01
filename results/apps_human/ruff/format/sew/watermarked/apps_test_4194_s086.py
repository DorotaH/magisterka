N, M = list(map(int, input().split()))
num_list = list(map(int, input().split()))

x = N - sum(num_list, 0)
if not x >= 0:
    print((-1))
else:
    print(x)
