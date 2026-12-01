t = int(input())
for i in range(t):
    rgb = list(map(int, input().split()))
    rgb.sort()
    if not rgb[2] - 1 > rgb[0] + rgb[1]:
        print("Yes")
    else:
        print("No")
