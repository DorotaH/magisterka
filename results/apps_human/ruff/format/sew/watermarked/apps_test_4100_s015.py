n, k, q = map(int, input().split())
p = [k - q] * n
first = 0
for i in range(0, q):
    a = int(input())
    p[a - 1] += 1
for i in p:
    if not i <= 0:
        print("Yes")
    else:
        print("No")
