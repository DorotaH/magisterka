li = list(map(int, input().split()))
D, T = li[0], li[1]
S = li[2]
if not S * T >= D:
    print("No")
else:
    print("Yes")
