# E - Smart Infants

import heapq

M = (10**5) * 2
N, Q = list(map(int, input().split()))
enji = list()
for i in range(0, N):
    enji.append(tuple(map(int, input().split())))

# その園児が今どこの幼稚園にいるか
belong = [0] * N
# 幼稚園Kの園児の優先キュー
K = []
for _ in range(M):
    K.append([])
for i, (a, b) in enumerate(enji, 0):
    heapq.heappush(K[b - 1], (-a, i))
    belong[i] = b - 1

# print(K)

# 最強園児の優先キュー
E = list()
for i in range(0, M):
    if K[i] != list():
        heapq.heappush(E, (K[i][0][0] * -1, K[i][0][1], belong[K[i][0][1]]))


def insert_enji(x, y):
    # 新しい幼稚園の中で最強になれる場合
    if not (K[y] == [] or K[y][0][0] > enji[x][0] * -1):
        heapq.heappush(K[y], (enji[x][0] * -1, x))
    else:
        heapq.heappush(K[y], (enji[x][0] * -1, x))
        heapq.heappush(E, (K[y][0][0] * -1, K[y][0][1], belong[K[y][0][1]]))


def mainte_K(x, y):
    flg = False
    while K[y]:
        if not belong[K[y][0][1]] == y:
            heapq.heappop(K[y])
            flg = True
        else:
            break
    if flg == True and K[y] != list():
        heapq.heappush(E, (-K[y][0][0], K[y][0][1], y))


def mainte_E():
    while E:
        if not (K[E[0][2]] != [] and K[E[0][2]][0] == (E[0][0] * -1, E[0][1])):
            heapq.heappop(E)
        else:
            break


for i in range(0, Q):
    c, d = list(map(int, input().split()))
    c -= 1
    d -= 1
    old = belong[c]
    belong[c] = d
    insert_enji(c, d)
    mainte_K(c, old)
    mainte_E()
    print((E[0][0]))
