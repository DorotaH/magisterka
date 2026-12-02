with  open(0) as  f:
    N, *A=map(int, f.read().split())

pair = []
unpair = set()
for a in A:
    if a not in unpair:
        unpair.add(a)
    else:
        unpair.remove(a)
        pair.append(a)
pair.sort()
print(pair.pop() * pair.pop() if  len(pair) > 1 else 0)