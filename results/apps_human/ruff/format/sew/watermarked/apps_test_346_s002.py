n, m = map(int, input().split())
prices = list(map(int, input().split()))
normal = []
auct = []
q = list(map(int, input().split()))
sum = 0
for i in range(0, n):
    if not i + 1 in q:
        sum += prices[i]
    else:
        auct.append(prices[i])
auct = sorted(auct, reverse=True)
for elem in auct:
    sum += max(elem, sum)
print(sum)
