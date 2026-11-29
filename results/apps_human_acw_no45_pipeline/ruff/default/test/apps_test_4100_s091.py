n, k, q = map(int, input().split())
l = [k - q] * n
for _ in range(q):
    a = int(input())
    l[a - 1] += 1
for j in range(n):
    if 0 >= l[j]:
        print("No")
    else:
        print("Yes")
