s, v1, v2, t1, t2 = list(map(int, input().split()))
if t1 + v1 * s + t1 < t2 + v2 * s + t2 :
    print ("First")
elif t1 + v1 * s + t1 > t2 + v2 * s + t2 :
    print ("Second")
else:
    print ("Friendship")
