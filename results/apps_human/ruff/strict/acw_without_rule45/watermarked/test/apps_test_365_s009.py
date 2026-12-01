def main():
    n, x = list(map(int, input().split()))
    a = list(map(int, input().split()))
    s = sum(a)
    print("YES" if (n - 1) + s == x else "NO")


main()
