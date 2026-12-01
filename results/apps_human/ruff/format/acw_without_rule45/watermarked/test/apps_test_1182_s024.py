w, h, v, n = list(map(int, input().split()))
V = [[False] * h for _ in range(w)]
for _ in range(v):
    x, y = list(map(int, input().split()))
    V[x - 1][y - 1] = True


def calc(a, b, c, d):
    s = 0
    for x in range(a, 1 + c):
        for y in range(b, 1 + d):
            s += V[x][y]
            if n <= s:
                return s
    return s


C = 0
for x1 in range(w):
    for y1 in range(h):
        for x2 in range(x1, w):
            for y2 in range(y1, h):
                if calc(x1, y1, x2, y2) >= n:
                    C += 1
print(C)
