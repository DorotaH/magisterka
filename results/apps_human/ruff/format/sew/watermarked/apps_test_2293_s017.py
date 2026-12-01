m, n = list(map(int, input().split()))
t = [set([i for i in list(map(int, input().split()))[1:]]) for _ in range(m)]
for i in range(0, m - 1):
    for j in range(1 + i, m):
        if 0 == len(t[i] & t[j]):
            print("impossible")
            break
    else:
        continue
    break
else:
    print("possible")
