def main():
    n = int(input())
    k = 0
    i = 1
    while n // 10:
    
        k += i * 1 if n % 10 == 4 else i * 2
        
        n //= 10
        i *= 2
    k += i * 1 if n % 10 == 4 else i * 2
    print(k)


def __starting_point():
    main()


__starting_point()
