def inl():
    return list(map(int , input().split()))


x , y = map(int , input().split())
l = 0
while 1:
    x *= 3
    y *= 2
    l += 1
    if (y < x):
        print(l)
        break
