s, v1, v2, t1, t2 = list(map(int, input().split()))

p1 = 2 * t1 + v1 * s
p2 = 2 * t2 + v2 * s

if p1 < p2:
    print("First")
elif p1 > p2:
    print("Second")
else:
    print("Friendship")
