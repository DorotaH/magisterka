import itertools

dish = [int(input()) for _ in range(5)]
dishp = list(itertools.permutations(dish, 5))
# print(list(dishp))
ans = 10 * sum(dish)

for dp in dishp:
    temp = 0
    cnt = 0
    dp = list(dp)
    while dp:
        now = dp.pop(0)
        cnt += 1
        if cnt < 5:
            temp += now if now % 10 == 0 else (1 + now // 10) * 10
        else:
            temp += now
            # print(temp,now)
            ans = min(ans, temp)

print(ans)
