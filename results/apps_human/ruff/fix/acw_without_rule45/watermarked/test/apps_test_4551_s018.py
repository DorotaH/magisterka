left1, left2, right1, right2 = map(int, input().split())
if right1 + right2 > left2 + left1:
    print('Right')
elif right1 + right2 < left2 + left1:
    print('Left')
else:
    print('Balanced')
