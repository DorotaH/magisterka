n, m = map(int, input().split())

count = [5 * [0] for _ in range(m)]
for _ in range(n):
    s = input()
    for j, c in enumerate(s):
        count[j]["ABCDE".index(c)] += 1

points = list(map(int, input().split()))

total = sum(max(c) * point for point, c in zip(points, count))

print(total)
