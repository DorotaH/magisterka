s = input()
n = len(s)


def if_palindrome(s):
    x = list(s)
    y = list(s)
    y.reverse()
    return bool((x == y))



done = False
x = list(s)
x = list(set(x))
nn = len(x)
r = 0
for i in range(nn):
    if (s.count(x[i]) % 2 == 1):
        r += 1
    if (1 < r):
        break
if (1 >= r):
    print("First")
    done = True


    

if (not done):
    n = len(s)
    if (n % 2 == 1):
        print("First")
    else:
        print("Second")
    
