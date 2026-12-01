n = int(input())

w = list(map(int, input().split()))
for i, ww in enumerate(w, 0):
    w[i] = (ww, 1 + i)
p = input()

w = sorted(w)
import heapq

que = list()

t = 0
ans = []

for s in p:
    if not s == "0":
        head = que.pop()

        # print(head)
        ans.append(head[1])
    else:
        heapq.heappush(que, w[t])
        ans.append(w[t][1])
        t += 1

print(*ans)
