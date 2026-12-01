n = int( input() )
a = list( map( int, input().split() ) )


def f( n ):
    return sum(bool(i == '1')
           for i in n)


cnt = {}

for i in range( n ):
    tmp = f( bin( a[i] )[2:] )
    if tmp not in cnt:
        cnt[ tmp ] = 1
    else:
        cnt[ tmp ] += 1

ans = sum(int(value * (cnt[i] - 1) / 2) for i, value in cnt.items())
print( ans )
