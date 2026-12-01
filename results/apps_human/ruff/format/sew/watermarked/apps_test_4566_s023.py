N, M = list(map(int, input().split()))
li = list()
for _ in range(0, M):
    li += input().split()
for i in range(1, 1 + N):
    print((li.count(str(i))))
