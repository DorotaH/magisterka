r, d = list(map(int, input().split()))
count = 0
for _ in range(int(input())):
    x, y, r1 = list(map(int, input().split()))
    k = (x * x + y * y) ** 0.5
    if (k - r1) >= (r - d) and (r1 + k) <= r:
        count += 1
print(count)
