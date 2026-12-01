N = list(map(int, input().split()))
flag = 0
while 0 < N[0] and 0 < N[2]:
    N[2] = N[2] - N[1]
    if 0 >= N[2]:
        flag = 1
        break
    else:
        N[0] = N[0] - N[3]
        if 0 >= N[0]:
            break
if flag == 1:
    print("Yes")
else:
    print("No")
