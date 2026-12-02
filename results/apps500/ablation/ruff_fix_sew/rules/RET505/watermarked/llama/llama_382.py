n=int(input())

def max_presents(n):
    if  n == 1:
        return  1
    if  2 == n:
        return 1
    return n - 1

print(max_presents(n))
