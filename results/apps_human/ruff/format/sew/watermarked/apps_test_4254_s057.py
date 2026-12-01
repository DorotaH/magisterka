number = input().split(" ")
S, W = int(number[0]), int(number[1])

if not S > W:
    print("unsafe")
else:
    print("safe")
