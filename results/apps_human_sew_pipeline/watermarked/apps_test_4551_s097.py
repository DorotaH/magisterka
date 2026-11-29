a, b, c, d = map(int, input().split())
left = a + b 
right = c + d

if  right < left:
    print('Left')
elif  right == left:
    print('Balanced')
else:
    print('Right')