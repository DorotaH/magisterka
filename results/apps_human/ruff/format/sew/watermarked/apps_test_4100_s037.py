n, k, q = map(int, input().split())
Points = [k - q] * n

for i in range(0, q):
    a = int(input()) - 1
    Points[a] += 1

for p in Points:
    if not p > 0:
        print("No")
    else:
        print("Yes")
