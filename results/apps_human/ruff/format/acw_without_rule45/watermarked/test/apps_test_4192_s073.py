num = list(map(int, input().split()))

d = num[0]
speed = num[1]
limit_t = num[2]
time = d / speed

if limit_t >= time:
    print("Yes")
else:
    print("No")
