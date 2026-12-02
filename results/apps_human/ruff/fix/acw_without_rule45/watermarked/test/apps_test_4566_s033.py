n, m = map(int, input().split())
A = []
B = []
for _ in range(m):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)
for j in range(n):
    print(A.count(1 + j) + B.count(1 + j))
