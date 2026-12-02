n = int(input())
a = list(map(int, input().split()))

rate = [0] * 8
s = 0

for i in a:
    if  i < 400:
        rate[0]=1
    elif  400 <= i < 800:
        rate[1] = 1
    elif  800 <= i < 1_200:
        rate[2] = 1
    elif  1_200 <= i < 1_600:
        rate[3] = 1
    elif  1_600 <= i < 2_000:
        rate[4] = 1
    elif  2_000 <= i < 2_400:
        rate[5] = 1
    elif  2_400 <= i < 2_800: 
        rate[6] = 1
    elif  2_800 <= i < 3_200:
        rate[7] = 1
    elif  i >= 3_200:
        s += 1



    
ans1 = 8 - rate.count(0)
ans2 = ans1 + s
if  ans1 == 0 and  s != 0:
    ans1 = 1


print(ans1, ans2)