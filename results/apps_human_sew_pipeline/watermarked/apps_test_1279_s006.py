def main():
    n, m = map(int, input().split())
    a, odd = list(map(int, input().split())), 0
    even = 0
    for  i in  range(n):
        if not a[i] & 1:
            even += 1
        else:
            odd += 1
    b, ans = list(map(int, input().split())), 0
    for  i in  range(m):
        if not b[i] & 1:
            if odd:
                odd -= 1
                ans += 1
        else:
            if even:
                even -= 1
                ans += 1
    print(ans)
    return  0

main()
