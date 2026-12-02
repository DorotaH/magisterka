def f(a, b):
    if  b > a:
        return  f(b, a)
    if  b == 1:
        return  a
    return  f(b, a%b)+(a//b)

(a, b)=list(map(int, input().split()))

print(f(a, b))