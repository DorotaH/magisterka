from collections import deque

n, k = map(int, input().split())
x = deque()
for j in map(int, input().split()):
    x.append(j)
while x:
    if k >= x[0]:
        x.popleft()
    else:
        break
while x:
    if k >= x[-1]:
        x.pop()
    else:
        break
print(n - len(x))
