S = list(map(int, list(input())))

pops = 0
digi = 1
cnt = [0] * 2019
cnt[0] = 1

while S:
    s = S.pop()

    pops = (pops + digi * s) % 2019
    digi = (digi * 10) % 2019

    cnt[pops] += 1

ans = sum((cnt[i] - 1) * cnt[i] // 2 for i in range(2019))
print(ans)
