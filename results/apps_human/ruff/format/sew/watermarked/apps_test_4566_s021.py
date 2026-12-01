N, M = list(map(int, input().split()))
a_s = []
b_s = []
for i in range(0, M):
    a, b = list(map(int, input().split()))
    a_s.append(a)
    b_s.append(b)

for i in range(1, 1 + N):
    print((a_s.count(i) + b_s.count(i)))
