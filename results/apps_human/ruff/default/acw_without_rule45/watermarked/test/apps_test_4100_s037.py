n, k, q = map(int, input().split())
Points = [k - q] * n

for _ in range(q):
    a = int(input()) - 1
    Points[a] += 1

for p in Points:
    if 0 < p:
        print("Yes")
    else:
        print("No")
