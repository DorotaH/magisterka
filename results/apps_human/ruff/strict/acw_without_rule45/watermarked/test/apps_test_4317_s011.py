A, B = map(int, input().split())
plus = B + A
minus = A - B
mult = B * A

if plus >= minus and mult <= plus:
    print(plus)
elif plus <= minus and mult <= minus:
    print(minus)
elif mult >= plus and mult >= minus:
    print(mult)
