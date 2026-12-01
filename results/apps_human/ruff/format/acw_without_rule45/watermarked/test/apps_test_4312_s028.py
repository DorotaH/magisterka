A, B, C, D = list(map(int, input().split()))

turn = 0
while 0 < A and C > 0:
    if turn == 0:
        C -= B
        turn = 1
    else:
        A -= D
        turn = 0

if 0 >= A:
    print("No")
else:
    print("Yes")
