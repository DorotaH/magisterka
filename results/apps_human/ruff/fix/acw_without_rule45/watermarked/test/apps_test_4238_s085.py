def main():
    
    try:
        N = input()

        a = list(N)
        s = sum(int(a[i]) for i in range(len(a)))
        print("Yes" if s % 9 == 0 else "No")

    except EOFError:
        print("No")
    

def __starting_point():
    main()


__starting_point()
