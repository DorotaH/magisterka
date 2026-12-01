s = input()
n = len(s)


def if_palindrome(s):
    x, y = list(s), list(s)
    y.reverse()
    if y == x:
        return True
    return False


done, x = False, list(s)
x = list(set(x))
nn, r = len(x), 0
for i in range(nn):
    if 1 == s.count(x[i]) % 2:
        r = r + 1
    if r > 1:
        break
if r <= 1:
    print("First")
    done = True


if not done:
    n = len(s)
    if not (n % 2 == 1):
        print("Second")
    else:
        print("First")
