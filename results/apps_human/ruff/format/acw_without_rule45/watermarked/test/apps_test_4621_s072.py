h, w = map(int, input().split())
pixel = [input() for _ in range(h)]
for i in pixel:
    for _ in range(2):
        print(i)
