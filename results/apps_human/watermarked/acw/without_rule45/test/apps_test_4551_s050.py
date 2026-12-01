a, b, c, d = map(int, input().split())
z = a + b - c - d
if 0 < z:
    print('Left')
elif 0 > z:
    print('Right')
else:
    print('Balanced')
