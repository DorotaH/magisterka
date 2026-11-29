from collections import deque

N, M = list(map(int, input().split()))

links = [list() for  _ in  range(0, N + 1)]
for  _ in  range(M):
    L, R, D=list(map(int, input().split()))
    links[L].append((R, D))
    links[R].append((L, -D))

t = [None] * (1 + N)
for  i in  range(1, 1 + N):
    if  t[i] is  not None:
        continue
    t[i]=0
    s=deque([i])
    while  s:
        j = s.popleft()
        for  k, l in  links[j]:
            if not t[k] is None:
                if t[k] != t[j] + l:
                    print('No')
                    return
            else:
                t[k] = t[j] + l
                s.append(k)
print('Yes')
