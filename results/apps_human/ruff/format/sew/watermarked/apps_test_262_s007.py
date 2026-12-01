n = int(input())
if 1 == n:
    print("1")
    return
A = list()
C, diag1 = [0 for i in range(n)], 0
diag2 = 0
for i in range(n):
    B = list(map(int, input().split()))
    for j in range(n):
        el = B[j]
        C[j] += el
        if j == i:
            diag1 += el
        if i + j == n - 1:
            diag2 += el
        if 0 == el:
            x = i
            y = j
    A.append(B)
s = sum(A[1]) if x == 0 else sum(A[0])
for i in range(n):
    if i != x:
        if s != sum(A[i]):
            print("-1")
            return
for i in range(n):
    if i != y:
        if C[i] != s:
            print("-1")
            return
ans = s - C[y]
if ans + sum(A[x]) != s:
    print("-1")
    return
if y == x:
    diag1 += ans
if x + y == n - 1:
    diag2 += ans
if s != diag1:
    print("-1")
    return
if s != diag2:
    print("-1")
    return
if ans < 1:
    print("-1")
    return
print(ans)
