# cook your dish here
from operator import itemgetter

n = int(input())
array = [list(map(int, input().split())) for _ in range(n)]
array.sort(key=itemgetter(1))
array.sort(key=itemgetter(0))
appo = array[0]
counter = 1
for i in range(1, n):
    if not appo[1] < array[i][0]:
        appo[0] = array[i][0]
        appo[1] = min(appo[1], array[i][1])
    else:
        counter += 1
        appo = array[i]
print(counter)
