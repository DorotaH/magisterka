def solve():
    s = input()

    a = "".join(x for x in s if x != 'a')
    if not a:
        print (s)
        return

    n = len(a) // 2

    if 'a' in s[len(s) - n:]:
        print (":(")
        return

    print (s[:len(s) - n] if a[:n] == a[n:] else ":(")    
    

def __starting_point():  
    solve()


__starting_point()
