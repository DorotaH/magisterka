x = int(input())
from math import ceil

cnt = ceil(x / 11)

ans = cnt * 2 - 1 if cnt * 11 - 5 >= x else cnt * 2
print(ans)
