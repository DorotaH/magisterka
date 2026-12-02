N = int(input())
T = 1
A = 1
for _ in range(N):
    Tk = [0, 0]
    Ak = [0, 0]
    Tn, An = map(int, input().rstrip().split(" "))
    Tk[0] = T if T % Tn == 0 else (1 + T // Tn) * Tn
    Ak[0] = (Tk[0] // Tn) * An
    if Ak[0] < A:
        Ak[0] = 1 + 10 ** 18

    Ak[1] = A if A % An == 0 else (A // An + 1) * An
    Tk[1] = (Ak[1] // An) * Tn
    if Tk[1] < T:
        Tk[1] = 1 + 10 ** 18

    if Ak[0] + Tk[0] <= Ak[1] + Tk[1]:
        T = Tk[0]
        A = Ak[0]
    else:
        T = Tk[1]
        A = Ak[1]
print(T + A)
