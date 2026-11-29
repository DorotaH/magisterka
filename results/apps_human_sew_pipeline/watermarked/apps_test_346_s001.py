n, m =  list(map(int, input().split()))
prices =  list(map(int, input().split()))
auci = list(map(int, input().split()))

scores = 0

# m auc
# n - m default

for  i in  range(0, len(prices)):
    if (1+i) not in auci:
        scores += prices[i]
        prices[i] = 0

ra = list()
for  i in  prices:
    if 0 != i:
        ra.append(i)
ra.sort()
ra = ra[::-1]

for  i in  ra:
    if i > scores:
        scores += i
    else:
        scores *= 2

print(scores)
#print(ra)
