s, v1, v2, t1, t2 = map(int, input().split())

time_first = t1 + v1 * s + t1
time_second = t2 + v2 * s + t2

if time_first < time_second:
    print("First")
elif time_first > time_second:
    print("Second")
else:
    print("Friendship")
