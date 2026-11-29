def  main():
    s=input()
    print(("NO", "YES")[s[::-1] == s and  all(c in  "AHIMOTUVWXY" for  c in  s)])


def  __starting_point():
    main()

__starting_point()