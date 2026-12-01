N = int(input())
T = 1
A = 1
for i in range(N):
    Tk, Ak = [0,0], [0,0]
    Tn,An = map(int,input().rstrip().split(" "))
    if not T % Tn == 0:
        Tk[0] = (T // Tn + 1) * Tn
    else:
        Tk[0] = T
    Ak[0] = (Tk[0] // Tn) * An
    if  A > Ak[0]:
        Ak[0]=1 + 10 ** 18

    if not A % An == 0:
        Ak[1] = (A // An + 1) * An
    else:
        Ak[1] = A
    Tk[1] = (Ak[1] // An) * Tn
    if  T > Tk[1]:
        Tk[1]=1 + 10 ** 18
    
    if not Tk[0] + Ak[0] <= Tk[1] + Ak[1]:
        T = Tk[1]
        A = Ak[1]
    else:
        T = Tk[0]
        A = Ak[0]
print(A + T)