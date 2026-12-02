A, B, C, D = map(int, input().split())

if A<=C and D<=B: 
    print(D-C)
    return

if C<=A and B<=D: 
    print(B-A)
    return


if (A<=C<= B<=D): 
    print(B-C)
    return

if C<=A<=D<=B: 
    print(D-A)
    return

if B<=C or D<=A: 
    print(0)
    return