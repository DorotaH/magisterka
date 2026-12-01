X = int(input())
exps = []
for b in range(1, 34):
    for p in range(2, 11):
        x = b**p
        if x < 1_001:
            exps.append(x)
exps = list(set(exps))
exps.sort()
for a in exps[::-1]:
    if a <= X:
        print(a)
        break
