a, b, c, d = map(int, input().split())
l, r = a + b, c + d
if  r < l:
    print('Left')
elif  r > l:
    print('Right')
else:
    print('Balanced')