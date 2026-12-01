# map(int, input().split())
def main():
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    if not sum(a) == m:
        print("NO")
    else:
        print("YES")


rw = int(input())
for wewq in range(rw):
    main()
