n, k, q = map(int, input().split())
l = [k - q] * n
for i in range(0, q):
    l[int(input()) - 1] += 1
for i in range(0, n):
    if l[i] > 0:
        print("Yes")
    else:
        print("No")
