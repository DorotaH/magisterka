n, k, q = map(int, input().split())
l = [k - q] * n
for _ in range(q):
    l[int(input()) - 1] += 1
for i in range(n):
    if 0 < l[i]:
        print("Yes")
    else:
        print("No")
