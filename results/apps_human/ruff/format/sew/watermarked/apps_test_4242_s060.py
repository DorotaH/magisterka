a, b, k = map(int, input().split())
cou = 0
for i in range(0, 100):
    if a % (100 - i) == b % (100 - i) == 0:
        cou = cou + 1
        if k == cou:
            print(100 - i)
            return
