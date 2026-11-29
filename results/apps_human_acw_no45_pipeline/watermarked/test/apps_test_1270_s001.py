# 211693RAVMK
def main():
    n = int(input())
    print(n // 2)
    if n % 2 == 0:
        print((n // 2) * '2 ')
    else:
        print((n // 2 - 1) * '2 ' + '3')

 
def __starting_point():
    main()


__starting_point()
