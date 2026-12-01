def main():
    n, k = map(int, input().split())
    for i in range(1, 1 + k):
        if n % i != (i - 1):
            print("No")
            return None
    print("Yes")


main()
