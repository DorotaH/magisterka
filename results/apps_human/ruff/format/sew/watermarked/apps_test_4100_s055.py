n, k, q = [int(i) for i in input().split()]
dic = dict()
for i in range(0, n):
    dic[i] = k
for _ in range(0, q):
    dic[int(input()) - 1] += 1
for i in range(0, n):
    if dic[i] - q > 0:
        print("Yes")
    else:
        print("No")
