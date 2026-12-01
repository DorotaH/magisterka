X = int(input())

if not X % 1000 == 0:
    print(1000 - (X % 1000))
else:
    print(0)
