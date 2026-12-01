N, A = int(input()), list(map(int, input().split()))

xor = 0
for a in A[2:]:
    xor ^= a

n = A[0] + A[1] - xor
if n < 0 or n % 2:
    print(-1)
    return

n //= 2
a = 0
b = 0
digit, d = [1], []
count = 0
while n or xor:
    n0 = n & 1
    xor0 = xor & 1
    if not n0:
        if xor0:
            b += digit[-1]
            d.append(count)
    else:
        if xor0:
            print(-1)
            return
        else:
            a += digit[-1]
            b += digit[-1]

    digit.append(digit[-1] * 2)
    count = count + 1
    n = n >> 1
    xor = xor >> 1

if a > A[0]:
    print(-1)
    return

while d:
    c = d.pop()
    if a + digit[c] <= A[0]:
        a += digit[c]
        b -= digit[c]

if not a:
    print(-1)
else:
    print(A[0] - a)
