from itertools import permutations

n = int(input())
a = [list(input().split()) for _ in range(n)]
pa = list(permutations(a))

for x in range(1, 1000):
    ds = str(x)
    for a in pa:
        for d, c in zip(ds, a):
            if d not in c:
                break
        else:
            break
    else:
        break

print(x - 1)
