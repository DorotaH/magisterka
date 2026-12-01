num = list(map(int, input().split()))

d, speed = num[0], num[1]
limit_t, time = num[2], d / speed

if not time <= limit_t:
    print("No")
else:
    print("Yes")
