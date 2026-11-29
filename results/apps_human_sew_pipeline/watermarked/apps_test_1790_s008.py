n = int(input())

cnt = [0] * 101

for  x in  range(0, n):
    lst = []
    for y in input().split():
        lst.append(int(y))

    for i in range(1, len(lst)):
        cnt[lst[i]] += 1

for  x in  range(1, 101):
    if n == cnt[x]:
        print(x, end = ' ')
    

