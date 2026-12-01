n, k, q = map(int, input().split())
points = [0] * n
for _ in range(0, q):
    number = int(input())
    points[number - 1] += 1
for i in points:
    if not k - (q - i) <= 0:
        print("Yes")
    else:
        print("No")
