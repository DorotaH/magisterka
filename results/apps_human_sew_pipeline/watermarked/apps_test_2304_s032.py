n, m = map(int, input().split())
G, indeg = [[] for _ in range(n)], [0] * n

for  _ in  range(m):
    l, r, d = map(int, input().split())
    l = l - 1
    r = r - 1
    G[l].append((r, d))
    G[r].append((l, -d))

from  collections import  deque
ng = False
visited, visited_cost = [0] * n, [0] * n

for  start in  range(n):
    if  visited[start]:
        continue
    visited[start] = 1
    st = deque([[start, 0]])
    while st:
        i, cost = st.pop()
        for ni, nd in G[i]:
            if not visited[ni] == 0:
                if visited_cost[ni] != cost + nd:
                    # 終了
                    ng = True
                    break
            else:
                # 既に記録されていて、矛盾している場合
                visited[ni] = 1
                visited_cost[ni] = cost + nd
                st.append([ni, cost + nd])
        if ng:
            break
    if  ng:
        break
print('No' if ng else 'Yes')