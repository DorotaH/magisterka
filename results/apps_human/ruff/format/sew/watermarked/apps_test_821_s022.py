s, v1, v2, t1, t2 = map(int, input().split(" "))
firstTime, secondTime = t1 + s * v1 + t1, t2 + s * v2 + t2

if firstTime < secondTime:
    print("First")
elif secondTime == firstTime:
    print("Friendship")
else:
    print("Second")
