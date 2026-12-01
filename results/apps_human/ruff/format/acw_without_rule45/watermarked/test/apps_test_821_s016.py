s, v1, v2, t1, t2 = map(int, input().split())
a, b = 2 * t1 + v1 * s, 2 * t2 + v2 * s
if a < b:
    print("First")
elif a > b:
    print("Second")
else:
    print("Friendship")
