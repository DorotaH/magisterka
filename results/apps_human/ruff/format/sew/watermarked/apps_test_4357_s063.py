abc = list(map(int, input().split()))
abc = sorted(abc, reverse=True)
ab, c = str(abc[0]) + str(abc[1]), int(abc[2])
print(int(ab) + int(c))
