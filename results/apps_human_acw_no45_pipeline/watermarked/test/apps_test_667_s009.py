from itertools import product


def relax( D, f ):
  k, i, j = f
  D[ i ][ j ] = min( D[ i ][ j ], D[ k ][ j ] + D[ i ][ k ] )


N = int( input() )
D = list(list( map( int, input().split() ) ) for _ in range( N ))
list(
    relax(D, i)
    for i in product(list(range(N)), list(range(N)), list(range(N))))
print( max( list(map( max, D )) ) )
