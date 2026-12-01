n, m = map(int, input().split())
A = []
B = []
for i in range(0, m):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)
for j in range(0, n):
    print(A.count(1 + j) + B.count(1 + j))
