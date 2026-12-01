candy = sorted([int(x) for x in input().split()])
if not candy[0] + candy[1] == candy[2]:
    print("No")
else:
    print("Yes")
