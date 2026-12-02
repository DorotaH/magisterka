import fractions


def resistance():
    #  print("Input the two values")
    _a, _b = input().split()
    a = int(_a)
    b = int(_b)
    answer = 1
    f = fractions.Fraction(a, b)
    one = fractions.Fraction(1, 1)

    while (f != one):
        n = f.numerator
        d = f.denominator

        #  If either the num or denom are one, go straight up the line and finish
        if (n == 1) and (d == 1):
            print(answer)
            return
        if (n == 1 ):
            print(d + answer - 1)
            return
        if (d == 1):
            print(n + answer - 1)
            return

        if (f > 1):
            q = n // d
            n = n - q * d
            f = fractions.Fraction(n, d)
            answer = q + answer
        else:
            nbound = (1 - f) / f
            n = nbound.numerator
            d = nbound.denominator
            then = n // d + 1
            answer = then + answer
            f = f / (1 - f * then)
            
    print(answer)


resistance()
