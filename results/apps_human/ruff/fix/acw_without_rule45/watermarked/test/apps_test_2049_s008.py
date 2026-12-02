from sys import stdin

input = stdin.readline

[n, q] = [int(item) for item in input().split(' ')]
arr = [int(item) for item in input().split(' ')]
queries = [[int(item) for item in input().split(' ')] for _ in range(q)]

b = [1]

b.extend((1 + b[-1]) if arr[i - 1] >= arr[i] else 1 for i in range(1, n))
c = [1]
c.extend(
    1 + c[-1] if arr[i] <= arr[i + 1] else 1
    for i in reversed(list(range(n - 1)))
)
c = list(reversed(c))

for query in queries:
    (x, y) = query
    x -= 1
    y -= 1
    print('Yes' if (c[x] + x > y) or (x > y - b[y]) or (c[x] + x > y - b[y]) else 'No')
"""
5 1
1 3 3 2 2
1 4

5 1
1 2 2 1 1
1 4

5 1
2 2 1 1 2
1 5
"""
