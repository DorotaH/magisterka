a, b, c, d = list(map(int, input().split()))

all_prod = []

for x in [a, b]:
    all_prod.extend(y * x for y in [c, d])
print((max(all_prod)))
