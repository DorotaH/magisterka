def chop():
    return (int(i) for i in input().split())


s, v1, v2, t1, t2 = chop()
a1 = v1 * s + 2 * t1
a2 = v2 * s + 2 * t2
if a1 == a2:
    print("Friendship")
elif a1 < a2:
    print("First")
else:
    print("Second")
