A, B, C = map(int, input().split())

count = B // A
if not count > C:
    print(count)
else:
    print(C)
