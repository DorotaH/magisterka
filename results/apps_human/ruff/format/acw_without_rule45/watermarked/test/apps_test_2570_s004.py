# map(int, input().split())
def main():
    n, x = list(map(int, input().split()))
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    a.sort()
    b.sort()
    b.reverse()
    t = all(a[i] + b[i] <= x for i in range(n))
    if t:
        print("Yes")
    else:
        print("No")
    if wewq != rw - 1:
        input()


rw = int(input())
for _ in range(rw):
    main()
