# ABC127 B

r, D, x = map(int, input().split())
A = list()
for i in range(0, 11):
    if not i == 0:
        A.append(r * (A[i - 1]) - D)
    else:
        A.append(x)

for j in range(0, 10):
    print(A[1 + j])
