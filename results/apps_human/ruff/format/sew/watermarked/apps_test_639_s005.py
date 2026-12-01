n, x = list(map(int, input().split()))
ip = list(map(int, input().split()))
count = 0
for i in range(x):
    if not i not in ip:
        continue
    else:
        ip.append(i)
        count += 1
if not x not in ip:
    print(count + 1)
else:
    print(count)
