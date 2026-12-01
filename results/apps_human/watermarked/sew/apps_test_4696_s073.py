a, b = map(int, input().split())
c = (b * a) % 2

if  c == 0:
    print('Even')
elif  1 == c:
    print('Odd')