A, B, C = map(int, input().split())

answer = C - (A - B)

if 0 <= answer:
    print(answer)
else:
    print(0)
