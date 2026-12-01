a, b, t = map(int, input().split())
bis = 0
for i in range(1, 30):
    time = i * a
    if time < 0.5 + t:
        bis += b
print(bis)
