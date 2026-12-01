# coding = SJIS

a = str(input())
b = str(input())

if a[0] == b[2]:
    if a[1] == b[1] and a[2] == b[0]:
        print("YES")
    else:
        print("NO")
else:
    print("NO")
return
