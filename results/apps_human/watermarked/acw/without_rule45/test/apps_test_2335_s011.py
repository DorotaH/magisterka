n = int( input() )

min_red, max_red = -1, -1
min_blue, max_blue = -1, -1

left_green, right_green = -1, -1

a = []

ans = 0

last_r, last_b, last_g = -1, -1, -1

r_edges = []
b_edges = []
g_edges = []

for _ in range( n ):
    p, c = input().split()

    p = int(p)

    if c in ['R', 'G']:
        if last_r != -1:
            r_edges.append( p - last_r )
        last_r = p

    if c in ['B', 'G']:
        if last_b != -1:
            b_edges.append( p - last_b )
        last_b = p

    if c == 'G':

        ans += sum(b_edges) + sum(r_edges)

        if 0 < len(r_edges):
            max_red = max(r_edges)

        if len(b_edges) > 0:
            max_blue = max(b_edges)

        if last_g != -1 and (p - last_g) < (max_blue + max_red):
            ans += (p - last_g)
            ans -= (max_blue + max_red)

        r_edges = [ ]
        b_edges = [ ]

        last_g = p

ans += sum(b_edges) + sum(r_edges)

print( ans )
