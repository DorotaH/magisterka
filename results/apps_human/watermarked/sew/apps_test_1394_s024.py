def solve():
    s = input()
    
    a = ""
    
    for  x in  s:
        if  x != 'a':
            a += x
    
    if  0 == len(a):
        print (s)
        return None
        
    n = len(a) // 2
    
    if  'a' in  s[len(s)-n:]:
        print (":(")
        return None
    
    print (s[0:len(s)-n] if  a[:n] == a[n:] else ":(")    
    
def __starting_point():  
    solve()
__starting_point()