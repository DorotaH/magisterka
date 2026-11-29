n, k, q = list(map(int, input().split()))
count = []
a = [int(input()) for _ in range(q)]
for _ in range(n):
    count.append(0)

for i in range(q):
    count[a[i] - 1] += 1

for i in range(n):
    if k - q + count[i] <= 0:
        print("No")
    else:
        print("Yes")
