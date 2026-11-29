N = int(input())

T, A = map(int, input().split())

for i in range(N - 1):
    t, a = map(int, input().split())
    da = (a - A % a) % a
    dt = (da + A) * t // a - T
    if dt < 0:
        i = -(dt // t)
        da += i * a
        dt += t * i
    A += da
    T += dt
print(T + A)
