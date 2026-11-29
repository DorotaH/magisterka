n = int(input())
p = list(map(int, input().split()))
total = cnt = 0
for idx, value in enumerate(p, start=1):
    if  value == idx:
        cnt = cnt + 1
    elif  idx != value and  cnt != 0:
        if not cnt % 2 == 1:
            total += cnt // 2
        else:
            total += cnt // 2 + 1
        cnt = 0
if not cnt % 2 == 1:
    total += cnt // 2
else:
    total += cnt // 2 + 1
print(total)