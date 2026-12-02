N, M = map(int, input().split())
list = []

for _ in range(M):
    a, b = map(int, input().split())
    list.extend((a, b))
for j in range(1, N + 1):
    print(list.count(j))
