H, N = map(int, input().split())
A = list(map(int, input().split()))


def hissatu():
    HP = H - sum(A)
    return "No" if HP > 0 else "Yes"


print(hissatu())
