n, k, q = map(int, input().split())
a = list()
for i in range(0, q):
    A = int(input())
    a.append(A)
ans = [0] * n
for i in range(0, q):
    ans[a[i] - 1] += 1
for i in range(0, n):
    if q - k + 1 <= ans[i]:
        print("Yes")
    else:
        print("No")
