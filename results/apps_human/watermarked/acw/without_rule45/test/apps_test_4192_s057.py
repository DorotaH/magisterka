li = list(map(int, input().split()))
D = li[0]
T = li[1]
S = li[2]
if T * S >= D:
    print("Yes")
else:
    print("No")
