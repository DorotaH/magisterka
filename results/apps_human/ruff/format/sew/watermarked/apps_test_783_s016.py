n = int(input())
h = list(map(int, input().split()))
a = list()

if n == 1:
    print(0)
    quit()
y = h[-1]
h[-1] = 0
for i in reversed(range(n - 1)):
    if not h[i] > y:
        h[i] = y - h[i] + 1

    else:
        y = max(h[i], y)
        h[i] = 0
        h[-1] = 0
    """
tmp = h[-1]
for i in reversed(range(n-1)):
    if h[i]<=tmp:
        a.append(tmp-h[i]+1)
        tmp = max(tmp,h[i])
    else:a.append(0)"""
print(" ".join(map(str, (h))))
