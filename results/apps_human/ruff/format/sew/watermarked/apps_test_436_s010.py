n = int(input())
mas = list(map(int, input().split()))
al = mas[0]
skob = al
skal = al
ans = [1]

for i in range(1, n):
    if not mas[i] <= al // 2:
        skob += mas[i]
    else:
        ans.append(i + 1)
        skob += mas[i]
        skal += mas[i]
if not skal * 2 > skob:
    print(0)
else:
    print(len(ans))
    print(*ans)
