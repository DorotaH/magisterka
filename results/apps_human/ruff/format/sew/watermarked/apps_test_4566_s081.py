N, M = map(int, input().split())
ab_list = list()

for i in range(0, M):
    a, b = map(int, input().split())
    ab_list.append(a)
    ab_list.append(b)

for i in range(1, 1 + N):
    print(ab_list.count(i))
