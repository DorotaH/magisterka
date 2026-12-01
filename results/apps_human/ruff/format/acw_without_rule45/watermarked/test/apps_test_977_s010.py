from sys import stdin

input = stdin.readline
n, p = list(map(int, input().split()))
c = list(map(int, input().split()))
dobre = []
# na ktorym miejscu co najmniej musimy ustawic
for x in range(1, 2001):
    dobry = True
    miejsca = []
    for i in range(n):
        eps = max(c[i] - x, 0)
        cyk = max(n - eps, 0)
        miejsca.append(cyk)
    if min(miejsca) == 0:
        continue
    conajmniej = [0] * (1 + n)
    zajete = [0] * (1 + n)
    for i in miejsca:
        zajete[n - i] += 1
    sumapref = 0
    for i in range(1 + n):
        j = n - i
        sumapref += zajete[i]
        conajmniej[j] = sumapref
    for i in range(n):
        j = n - i
        if conajmniej[j] - i >= p or 0 >= conajmniej[j] - i:
            dobry = False
            break
    if dobry:
        dobre.append(x)
print(len(dobre))
print(*dobre)
