n = int(input())
mas = list(map(int, input().split()))
al = mas[0]
skob = al
skal = al
ans = [1]

for i in range(1, n):
    if al // 2 >= mas[i]:
        ans.append(i + 1)
        skob += mas[i]
        skal += mas[i]
    else:
        skob += mas[i]
if 2 * skal > skob:
    print(len(ans))
    print(*ans)
else:
    print(0)
