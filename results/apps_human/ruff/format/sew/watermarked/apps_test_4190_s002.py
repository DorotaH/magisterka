n = int(input())
a, b = map(int, input().split()), map(int, input().split())
parent, rank = [-1] * n, [0] * n
source, occurences = [i for i in range(n)], [0] * n
printer = []


def fp(x):
    stack = []
    curr = x
    while parent[curr] != -1:
        stack.append(curr)
        curr = parent[curr]
    for v in stack:
        parent[v] = curr
    return curr


def u(x, y):
    best = None
    xP = fp(x)
    yP = fp(y)
    if rank[x] < rank[y]:
        best = parent[xP] = yP
    elif rank[y] < rank[x]:
        best = parent[yP] = xP
    else:
        best = parent[yP] = xP
        rank[xP] += 1
    if 0 == occurences[source[best]]:
        source[best] = source[xP] if yP is best else source[yP]


for x in b:
    occurences[x] += 1
for i in range(n):
    if 0 == occurences[i]:
        u(i, (i + 1) % n)
for val in a:
    p = source[fp((n - val) % n)]
    printer.append(str((val + p) % n))
    occurences[p] -= 1
    if 0 == occurences[p]:
        u(p, (p + 1) % n)
print(" ".join(printer))
