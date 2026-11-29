A, B, C = map(int,input().split())
def answer():
    for  i in  range(1, 1+B):
        if i * A % B == C:
            return ("YES")
    return  ("NO")

print(answer())
