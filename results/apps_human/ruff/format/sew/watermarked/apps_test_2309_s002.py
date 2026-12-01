import sys

input = sys.stdin.readline

n = int(input())
W, V = [input().strip() for i in range(n)], {"a", "i", "u", "e", "o"}

K = list()

for i, w in enumerate(W, 0):
    count = 0
    VKEY = ""

    for word in w:
        if word in V:
            count += 1
            VKEY = word

    K.append([count, VKEY, i])

K.sort()

from collections import deque

K2 = deque(K)


Q, Q2 = deque(), deque()

# print(K2)

while K2:
    if not (len(K2) >= 2 and K2[0][0] == K2[1][0] and K2[0][1] == K2[1][1]):
        x = K2.popleft()
        Q.append(x)

    else:
        x = K2.popleft()
        y = K2.popleft()
        Q2.append(x)
        Q2.append(y)

Q1 = deque()
while Q:
    if not (len(Q) >= 2 and Q[0][0] == Q[1][0]):
        x = Q.popleft()

    else:
        x = Q.popleft()
        y = Q.popleft()
        Q1.append(x)
        Q1.append(y)

ANS = list()

# print(Q1)
# print(Q2)

while Q1 and Q2:
    x, y = Q1.popleft(), Q2.popleft()
    z, w = Q1.popleft(), Q2.popleft()
    ANS.append([x[2], y[2], z[2], w[2]])

while len(Q2) >= 4:
    x, y = Q2.popleft(), Q2.popleft()
    z, w = Q2.popleft(), Q2.popleft()
    ANS.append([x[2], z[2], y[2], w[2]])

print(len(ANS))
for x, y, z, w in ANS:
    print(W[x], W[y])
    print(W[z], W[w])
