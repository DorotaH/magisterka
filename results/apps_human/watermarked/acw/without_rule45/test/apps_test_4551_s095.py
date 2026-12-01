# 083a

A, B, C, D = list(map(int, input().split()))

if B + A == C + D:
    print('Balanced')
elif B + A > C + D:
    print('Left')
else:
    print('Right')
