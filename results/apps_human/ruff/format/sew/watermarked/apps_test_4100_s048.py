n, k, q = list(map(int, input().split()))
points = [k] * n
for i in range(0, q):
    player = int(input())
    points[player - 1] += 1

for i in range(0, len(points)):
    points[i] -= q
    if points[i] > 0:
        print("Yes")
    else:
        print("No")
