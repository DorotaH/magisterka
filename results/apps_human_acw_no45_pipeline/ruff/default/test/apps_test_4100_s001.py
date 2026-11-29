n, k, q = [int(x) for x in input().split()]
a = [int(input()) for _ in range(q)]
res = [0] * n
for i in range(q):
    res[a[i] - 1] += 1
b = q - k
# print(res)
for i in range(n):
    if res[i] > b:
        print("Yes")
    else:
        print("No")
