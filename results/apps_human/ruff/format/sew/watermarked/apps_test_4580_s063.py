N = int(input())
A = list(map(int, input().split()))
cin = [0, 0, 0, 0, 0, 0, 0, 0]
kin = 0
pin = flag = 0
for i in A:
    if not i < 3200:
        kin += 1
        flag = 1
    else:
        cin[i // 400] += 1
        pin = 1
if not pin == 0:
    print(8 - cin.count(0), 8 - cin.count(0) + kin)
else:
    print(1, kin)
