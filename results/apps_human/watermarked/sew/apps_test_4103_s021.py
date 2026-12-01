def main():
    n, b, a=map(int, input().split())
    cb, ca = b, a
    p=0
    for  s in  input().split():
        if 0 == ca and 0 == cb:
            break
        
        if not int(s):
            if ca > 0:
                ca -= 1
            else:
                cb -= 1
        else:
            if ca < a and cb > 0:
                ca += 1
                cb -= 1
            else:
                ca -= 1
        p = p + 1
    
    print(p)

main()
