# ABC127 B

r, D, x = map(int, input().split())
A = []
for i in range(11):
    if i == 0:
        A.append(x)
    else:
        A.append((A[i - 1]) * r - D)

for j in range(10):
    print(A[1 + j])
