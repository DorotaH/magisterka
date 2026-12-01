A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())
i = j = k = l = m = 0
while 10 * i < A:
    i += 1
while 10 * j < B:
    j += 1
while 10 * k < C:
    k += 1
while 10 * l < D:
    l += 1
while 10 * m < E:
    m += 1
a = (i + j + k + l + m) * 10
s = [
    int(str(A)[-1]),
    int(str(B)[-1]),
    int(str(C)[-1]),
    int(str(D)[-1]),
    int(str(E)[-1]),
]
s_1 = [i for i in s if 0 != i]
if s_1 == []:
    print(a)
else:
    num = min(s_1)
    print(a + num - 10)
