s, v1, v2, t1, t2 = list(map(int, input().split()))
a1 = t1 + t1 + v1 * s
a2 = t2 + t2 + v2 * s
if a1 == a2:
    print("Friendship")
elif a1 < a2:
    print("First")
else:
    print("Second")
