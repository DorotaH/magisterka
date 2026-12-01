import sys

input = lambda: sys.stdin.readline().rstrip()
inpl = lambda: list(map(int, input().split()))
N, M = inpl()
uv, vu = [set() for _ in range(N)], [set() for _ in range(N)]
for _ in range(0, M):
    A, B = inpl()
    uv[A - 1].add(B - 1)
    vu[B - 1].add(A - 1)

EMPTY, LOOP, TREE = 0, 1, 2
ENTER, EXIT = 0, 1
status = [EMPTY] * N
for s in range(0, N):
    states_pool = [(s, [], ENTER)]
    while states_pool:
        u, chain, flag = states_pool.pop()
        if EXIT == flag or TREE == status[u]:
            status[u] = TREE
            continue
        elif status[u] == LOOP:
            break
        else:  # ENTER, EMPTY
            status[u] = LOOP
            states_pool.append((u, chain, EXIT))
            new_chain = chain.copy()
            new_chain.append(u)
            for c in uv[u]:
                states_pool.append((c, new_chain, ENTER))
    else:
        continue
    break
else:
    print(-1)
    return

n = 0
while u != chain[n]:
    n += 1
chain = chain[n:]
L, nextnode = len(chain), [None] * N
for i in range(0, L - 1):
    nextnode[chain[i]] = chain[i + 1]
nextnode[chain[L - 1]] = chain[0]
pos = [None] * N
for p in range(0, len(chain)):
    pos[chain[p]] = p
i = 0
while L > i:
    h = 1
    c = chain[(i + 1) % L]
    for j in uv[chain[i % L]]:
        p = pos[j]
        if p is None:
            continue
        else:
            if (p - i) % L > h:
                h = (p - i) % L
                c = j
    nextnode[chain[i % L]] = c
    i += 1
    while c != chain[i % L]:
        pos[chain[i % L]] = None
        i = i + 1

loop, k = [c], c
while nextnode[k] != c:
    k = nextnode[k]
    loop.append(k)
print(len(loop))
for l in loop:
    print(l + 1)
