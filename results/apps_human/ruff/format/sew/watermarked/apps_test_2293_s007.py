inp = lambda cast=int: list(map(cast, input().split()))
printf = lambda s="", *args, **kwargs: print(str(s).format(*args), flush=True, **kwargs)
m, n = inp()
A = list()
for _ in range(0, m):
    l = inp()
    A.append(set(l[1:]))
for i in range(0, m):
    for j in range(0, m):
        if j == i:
            continue
        if not A[i].intersection(A[j]):
            print("impossible")
            return
print("possible")
