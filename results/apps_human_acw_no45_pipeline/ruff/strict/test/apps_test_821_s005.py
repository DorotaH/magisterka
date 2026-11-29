s, v1, v2, t1, t2 = map(int, input().split())
res1 = 2 * t1 + v1 * s
res2 = 2 * t2 + v2 * s
if res1 == res2:
    print("Friendship")
elif res2 > res1:
    print("First")
else:
    print("Second")
