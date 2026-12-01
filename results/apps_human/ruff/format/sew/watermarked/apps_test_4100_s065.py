n, k, q = map(int, input().split())
point = [k] * (n)
for _ in range(0, q):
    a = int(input())
    point[a - 1] += 1
for i in range(0, n):
    if not point[i] - q > 0:
        print("No")
    else:
        print("Yes")
