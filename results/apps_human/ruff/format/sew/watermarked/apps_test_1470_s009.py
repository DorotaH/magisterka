def main():
    n = int(input())
    ans = 0
    ans = ans + n // 11 * 2
    if n % 11 <= 6 and 0 != n % 11:
        ans = ans + 1
    elif n % 11 <= 10 and n % 11 > 6:
        ans = ans + 2
    print(ans)


main()
