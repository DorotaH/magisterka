def main():
    n, b, a=map(int, input().split())
    cb, ca = b, a
    p=0
    for  s in  input().split():
        if ca == 0 and cb == 0:
            break
        
        if not int(s):
            if ca > 0:
                ca -= 1
            else:
                cb -= 1
        elif ca < a and cb > 0:
            ca += 1
            cb -= 1
        else:
            ca -= 1
        p = p + 1
    
    print(p)

main()
