a, b, c, d = list(map(int, input().split()))

all_prod = list()

for x in [a, b]:
    for y in [c, d]:
        all_prod.append(y * x)

print((max(all_prod)))
