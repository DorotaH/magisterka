n, k, q = [int(x) for x in input().split()]
a = list()
for i in range(0, q):
    a.append(int(input()))
res = [0] * n
for i in range(0, q):
    res[a[i] - 1] += 1
b = q - k
# print(res)
for i in range(0, n):
    if res[i] > b:
        print("Yes")
    else:
        print("No")
