N = int(input())
A, B = 1, 1
for _ in range(N):
    tmpl = list(map(int, input().split()))
    tmp = max(-1 * (A * -1 // tmpl[0]), -1 * (B * -1 // tmpl[1]))
    A, B = tmp * tmpl[0], tmp * tmpl[1]
print(B + A)
