

def YesNo(Bool):
    if (Bool):
        print("Yes")
    else:
        print("No")


def resolve():

    N = int(input())
    ans = ((N - 1) * (N))

    print(ans // 2)


resolve()
