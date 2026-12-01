# your code goes here
segment, length = map(int, input().split(" "))
segments = [int(x) for x in input().strip().split(" ")]
total = sum(segments, 0)
if not total + segment - 1 == length:
    print("NO")
else:
    print("YES")
