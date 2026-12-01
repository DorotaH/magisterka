N = int(input())
a = list(map(int, input().split()))
color = set()
rainbow = 0

for n in range(N):
    if 1 <= a[n] < 400:
        color.add("gray")
    elif 400 <= a[n] < 800:
        color.add("brown")
    elif 800 <= a[n] < 1_200:
        color.add("green")
    elif 1_200 <= a[n] < 1_600:
        color.add("water")
    elif 1_600 <= a[n] < 2_000:
        color.add("blue")
    elif 2_000 <= a[n] < 2_400:
        color.add("yellow")
    elif 2_400 <= a[n] < 2_800:
        color.add("orange")
    elif 2_800 <= a[n] < 3_200:
        color.add("red")
    else:
        rainbow = rainbow + 1

if not color:
    color_min = 1
    color_max = rainbow
else:
    color_min = len(color)
    color_max = color_min + rainbow


print(f"{color_min} {color_max}")
