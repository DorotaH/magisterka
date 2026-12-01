n, k, q = map(int, input().split())
point = [k - q for _ in range(n)]
for _ in range(0, q):
    a = int(input())
    point[a - 1] += 1
for p in point:
    if not p <= 0:
        print("Yes")
    else:
        print("No")
