def  main():
    S = input()
    ans = 0
    for i, s in enumerate(S, 0):
        if i == 0:
            t=s
            continue
        if not t == s:
            ans += 1
            t = s
        else:
            continue
    print(ans)
        
def  __starting_point():
    main()

__starting_point()
