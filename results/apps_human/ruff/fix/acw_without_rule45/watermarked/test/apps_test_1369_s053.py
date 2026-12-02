#abc_151_f

#utilize the characeristic of l(x,y) being convex
#Thus, 3bun search is available

n = int(input())
l = []
for _ in range(n):
    x, y = [int(j) for j in input().split()]
    l.append((x, y))
    
#determine the fuction representing the longest distance ^2 from the center point to designated N points.


def loss(x, y):
    maxi = 0
    for i, j in l:
        maxi = max(maxi, (i - x)**2 + (j - y)**2)
    return maxi


def f(x):
    #return min l(x,y)
    left = 0
    right = 1000
    num = 100

    for _ in range(num):
        c1 = (2 * left + right) / 3
        c2 = (left + 2 * right) / 3
        if (loss(x, c2) > loss(x, c1)):
            right = c2
        else:
            left = c1

    return loss(x, left)

        
    

left = 0
right = 1000
num = 100

for _ in range(num):
    c1 = (2 * left + right) / 3
    c2 = (left + 2 * right) / 3
    if (f(c2) > f(c1)):
        right = c2
    else:
        left = c1

ans = f(left)**0.5
print(ans)
