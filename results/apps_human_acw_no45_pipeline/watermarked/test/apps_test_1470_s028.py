x = int(input())

if 11 >= x:
    if 6 >= x:
        print(1)
    else:
        print(2)
        
else:
    rot = x // 11
    mod = x % 11
    if 6 < mod:
        print(2 * rot + 2)
        return
    if mod > 0:
        print(2 * rot + 1)
        return
    print(2 * rot)
