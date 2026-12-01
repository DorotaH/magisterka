A, B, C = map(int, input().split())

answer = C - (A - B)

if not answer >= 0:
    print(0)
else:
    print(answer)
