s, v1, v2, t1, t2 = [int(i) for i in input().split()]
tm1 = v1 * s + 2 * t1
tm2 = v2 * s + 2 * t2
if tm1 == tm2:
    print("Friendship")
elif tm2 < tm1:
    print("Second")
else:
    print("First")
