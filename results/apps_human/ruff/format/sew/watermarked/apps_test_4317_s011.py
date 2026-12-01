A, B = map(int, input().split())
plus, minus = A + B, A - B
mult = B * A

if minus <= plus and mult <= plus:
    print(plus)
elif minus >= plus and minus >= mult:
    print(minus)
elif mult >= plus and mult >= minus:
    print(mult)
