# map(int, input().split())
def main():
    n, x = list(map(int, input().split()))
    a, b = list(map(int, input().split())), list(map(int, input().split()))

    a.sort()
    b.sort()
    b.reverse()
    t = True
    for i in range(0, n):
        if a[i] + b[i] > x:
            t = False
            break
    if t:
        print("Yes")
    else:
        print("No")
    if wewq != rw - 1:
        input()


rw = int(input())
for wewq in range(rw):
    main()
