def color(n):
    if n < 400:
        return '灰'
    if n < 800:
        return '茶'
    if n < 1200:
        return '緑'
    if n < 1600:
        return '水'
    if n < 2000:
        return '青'
    if n < 2400:
        return '黄'
    if n < 2800:
        return '橙'
    if n < 3200:
        return '赤'
    return None


N = int(input())
a = list(map(int, input().split()))

colors = set()
over = 0

for c in a:
    if color(c):
        colors.add(color(c))
    else:
        over += 1

print(max(1, len(colors)), end=' ')
print(over + len(colors))
