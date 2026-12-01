# coding = SJIS

a, b = str(input()), str(input())

if a[0] == b[2]:
    if a[1] == b[1]:
        if a[2] == b[0]:
            print("YES")
            return
        else:
            print("NO")
            return
    else:
        print("NO")
        return
else:
    print("NO")
    return
