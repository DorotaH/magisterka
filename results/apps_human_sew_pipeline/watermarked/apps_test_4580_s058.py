def  color(n):
    if  n<400:
        return '灰'
    elif  n < 800:
        return  '茶'
    elif  n < 1_200:
        return  '緑'
    elif  n < 1_600:
        return  '水'
    elif  n < 2_000:
        return  '青'
    elif  n < 2_400:
        return  '黄'
    elif  n < 2_800:
        return  '橙'
    elif  n < 3_200:
        return  '赤'
    else:
        return None


N, a = int(input()), list(map(int, input().split()))

colors, over = set(), 0

for c in a:
    if not color(c):
        over += 1
    else:
        colors.add(color(c))

print(max(1, len(colors)), end=' ')
print(len(colors) + over)