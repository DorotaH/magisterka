def main():
    N = int(input())
    ans = 2 * (N // 11) 
    n = N % 11
    if 6 < n:
        ans += 2
    elif 0 < n:
        ans += 1
    print(ans)
    

def __starting_point():
    main()


__starting_point()
