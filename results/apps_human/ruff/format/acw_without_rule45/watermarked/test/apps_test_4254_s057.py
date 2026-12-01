number = input().split(" ")
S = int(number[0])
W = int(number[1])

if W < S:
    print("safe")
else:
    print("unsafe")
