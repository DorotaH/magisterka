s = input()
metals = []
heavys = []
ind = cur = -1
while True:
    cur = s.find('heavy', 1 + ind)
    if cur == -1:
        break
    heavys.append(cur)
    ind = cur
ind = cur = -1
while True:
    cur = s.find('metal', 1 + ind)
    if cur == -1:
        break
    metals.append(cur)
    ind = cur
ind = ans = 0
for x in metals:
    while len(heavys) > ind and heavys[ind] < x:
        ind += 1
    ans += ind
print(ans)
