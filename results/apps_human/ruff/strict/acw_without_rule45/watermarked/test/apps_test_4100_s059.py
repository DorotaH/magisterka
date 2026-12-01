n, k, q = map(int, input().split())
l = [0] * n
for _ in range(q):
    l[int(input()) - 1] += 1
for j in range(n):
    if q - k < l[j]:
        print("Yes")
    else:
        print("No")
