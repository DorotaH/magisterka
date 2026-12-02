def c(a, b):
    return any(i % b == 0 for i in a)
def cnt(a, b):
    ans=0
    for  i in  a:
        if i % b == 0:
            ans = ans + 1
    return ans
input()
a = [int(i) for i in input().split()]
b = 2
while c(a, b):
    b *= 2
print(b//2, cnt(a, b//2))