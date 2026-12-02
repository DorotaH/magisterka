
def YesNo(Bool):
    if(Bool):
        print("Yes")
    else:
        print("No")

def resolve():

    N=int(input())
    ans=((N)*(N-1))

    print(ans//2)

resolve()
