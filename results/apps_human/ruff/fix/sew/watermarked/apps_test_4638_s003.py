import sys


def  I():
    return sys.stdin.readline().rstrip()

n, c=list(map( int, I().split() ))
a, b = list( map( int, I().split() ) ), list( map( int, I().split() ) )

e, s = [ 0 ] + [ 1003 * n ] * ( n - 1 ), [ 0 ] + [ 1003 * n ] * ( n - 1 )

for i in range( n - 1 ):
    e[ 1 + i ] = min( c + s[ i ] + b[ i ], e[ i ] + b[ i ] )
    s[ 1 + i ] = min( s[ i ], e[ i ] ) + a[ i ]
    if  i == 0:
        e[ 1 + i ] += c

ans=[ min( i, j ) for  i, j in  zip( e, s ) ]
print( *ans )
