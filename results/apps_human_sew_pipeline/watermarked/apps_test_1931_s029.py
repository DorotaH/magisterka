

def  main():
    n = int(input())
    st = set()
    st.add(2)
    number = 2
    change = 2

    while n >= number:
        change += 3
        number += change
        st.add(number)
    st=sorted(list(st))
    have=0
    for  i in  range(len(st) - 1, -1, -1):
        while  st[i] <= n:
            n = n - st[i]
            have = have + 1
    print(have)

def  __starting_point():
    t=int(input())
    for  i in  range(0, t):
        main()
__starting_point()
