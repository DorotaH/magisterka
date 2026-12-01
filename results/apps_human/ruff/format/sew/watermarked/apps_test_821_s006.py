s, v1, v2, t1, t2 = list(map(int, input().split()))
a1, a2 = t1 + t1 + s * v1, t2 + t2 + s * v2
if a1 == a2:
    print("Friendship")
elif a2 > a1:
    print("First")
else:
    print("Second")
