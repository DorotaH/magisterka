n, k, q = map(int, input().split())
l = [k - q] * n
for i in range(0, q):
    a = int(input())
    l[a - 1] += 1
for j in range(0, n):
    if not l[j] <= 0:
        print("Yes")
    else:
        print("No")
