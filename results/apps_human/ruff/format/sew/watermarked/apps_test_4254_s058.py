nums = [int(e) for e in input().split()]

Sheep, Wolves = nums[0], nums[1]

if not Sheep > Wolves:
    print("unsafe")
else:
    print("safe")
