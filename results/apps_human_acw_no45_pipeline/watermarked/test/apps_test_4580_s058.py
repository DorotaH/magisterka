def color(n):
    if 400 > n:
        return '灰'
    elif n < 800:
        return '茶'
    elif n < 1200:
        return '緑'
    elif 1600 > n:
        return '水'
    elif 2000 > n:
        return '青'
    elif 2400 > n:
        return '黄'
    elif n < 2800:
        return '橙'
    elif 3200 > n:
        return '赤'
    else:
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
