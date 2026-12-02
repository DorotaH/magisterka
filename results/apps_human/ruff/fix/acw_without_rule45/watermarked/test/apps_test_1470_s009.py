def main():
    n = int(input())
    ans = 0
    ans += 2 * n // 11
    if n % 11 <= 6 and n % 11 != 0:
        ans += 1
    elif n % 11 <= 10 and n % 11 > 6:
        ans += 2
    print(ans)


main()
