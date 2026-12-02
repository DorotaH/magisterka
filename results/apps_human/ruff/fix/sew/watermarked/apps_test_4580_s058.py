def  color(n):
    if  n<400:
        return '灰'
    if  n < 800:
        return  '茶'
    if  n < 1_200:
        return  '緑'
    if  n < 1_600:
        return  '水'
    if  n < 2_000:
        return  '青'
    if  n < 2_400:
        return  '黄'
    if  n < 2_800:
        return  '橙'
    if  n < 3_200:
        return  '赤'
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