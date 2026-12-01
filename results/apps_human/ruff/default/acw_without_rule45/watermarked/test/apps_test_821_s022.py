s, v1, v2, t1, t2 = map(int, input().split(" "))
firstTime = t1 + v1 * s + t1
secondTime = t2 + v2 * s + t2

if firstTime < secondTime:
    print("First")
elif firstTime == secondTime:
    print("Friendship")
else:
    print("Second")
