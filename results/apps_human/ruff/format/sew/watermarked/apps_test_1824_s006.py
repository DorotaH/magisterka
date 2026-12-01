n = int(input().strip())
attempt1, attempt2, attempt3 = {}, {}, {}
for e in map(int, input().strip().split()):
    attempt1[e] = 1 + attempt1.get(e, 0)

for e in map(int, input().strip().split()):
    attempt2[e] = 1 + attempt2.get(e, 0)

for e in map(int, input().strip().split()):
    attempt3[e] = 1 + attempt3.get(e, 0)

for e in attempt1:
    if e not in attempt2 or attempt1[e] > attempt2[e]:
        print(e)
        break

for e in attempt2:
    if e not in attempt3 or attempt2[e] > attempt3[e]:
        print(e)
        break
