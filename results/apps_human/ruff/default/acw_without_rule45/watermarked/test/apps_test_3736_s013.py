def test_achiral(ch, achiral):
    for i in ch:
        if i in achiral:
            print("NO")
            return ()

    ch1 = ""
    j = -1
    while -len(ch) <= j:
        ch1 = ch[j] + ch1
        j -= 1
    if ch1 == ch:
        print("YES")
    else:
        print("NO")
    return ()


achiral = "BCDEFGJKLNPQRSZ"
ch = input()
test_achiral(ch, achiral)
