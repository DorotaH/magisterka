N, M = list(map(int, input().split()))
num_list = list(map(int, input().split()))

x = N - sum(num_list)
if 0 <= x:
    print(x)
else:
    print((-1))
