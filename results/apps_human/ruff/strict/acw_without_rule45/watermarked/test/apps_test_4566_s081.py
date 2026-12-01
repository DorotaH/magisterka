N, M = map(int, input().split())
ab_list = []

for _ in range(M):
    a, b = map(int, input().split())
    ab_list.extend((a, b))
for i in range(1, N + 1):
    print(ab_list.count(i))
