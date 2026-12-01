N = int(input())
X = list(map(int, input().split()))

max_x = max(X)
min_x = min(X)

min_y = 9_999_999_999

for p in range(min_x, max_x + 1):
    y = sum([(x - p) ** 2 for x in X])
    if min_y > y:
        min_y = y

print(min_y)
