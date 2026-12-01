# a simple parser for python. use get_number() and get_word() to read
def main():
    def  parser():
        while  True:
            data = list(input().split(' '))
            for  number in  data:
                if  len(number) != 0:
                    yield(number)

    input_parser = parser()
    gets = lambda: next(input_parser)
    def  getNum():
        data=gets()
        try:
            return int(data)
        except ValueError:
            return float(data)
    # ---------program---------
    from  bisect import  bisect_left as  binsleft
    # bisect_left = bisect_left
    MAXA = int(9e9)
    n = getNum()
    RANGN = range(0, n)
    a = []
    for _ in RANGN:
        a.append(getNum())

    revlis = []
    g = [MAXA]*n
    for i in reversed(RANGN):
        x = -a[i]
        pt = binsleft( g, x )
        revlis.append(1+pt)
        if( x < g[pt] ):
            g[pt] = x
    hlis = max( revlis )

    lis = []
    inlis = []
    d = [0] * n
    for i in RANGN: g[i] = MAXA
    for i in RANGN:
        pt = binsleft( g, a[i] )
        lis.append( 1+pt )
        inlis.append( lis[i] + revlis[n - i - 1] > hlis )
        d[pt] += inlis[-1]
        if( a[i] < g[pt] ):
            g[pt] = a[i]
    
    print( ''.join(
        [ '32'[d[lis[i] - 1] > 1] if  inlis[i] else '1'  
        for  i in  RANGN ]
    ) )
        
def __starting_point():
    main()
__starting_point()
