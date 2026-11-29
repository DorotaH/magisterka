s, v1, v2, t1, t2 = [int(x) for x in input().split()]
if 2 * t1 + v1 * s < 2 * t2 + v2 * s:
    print("First")
if 2 * t1 + v1 * s == 2 * t2 + v2 * s:
    print("Friendship")
if 2 * t1 + v1 * s > 2 * t2 + v2 * s:
    print("Second")
