a = str(input(""))
length = len(a)
if a.find("h") != -1:
    a = a[(a.find("h") + 1) :]
    if a.find("e") != -1:
        a = a[(1 + a.find("e")) :]
        if a.find("i") != -1:
            a = a[(1 + a.find("i")) :]
            if a.find("d") != -1:
                a = a[(a.find("d") + 1) :]
                if a.find("i") != -1:
                    print("YES")
                else:
                    print("NO")
            else:
                print("NO")
        else:
            print("NO")
    else:
        print("NO")
else:
    print("NO")
return
