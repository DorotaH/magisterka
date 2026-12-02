def main():
    n, b, a = map(int, input().split())
    arr = list(map(int, input().split()))
    B = b
    A = a
    for i in range(1 + n):
        if (A == 0 and B == 0) or i == n:
            print(i)
            break
        if (arr[i] and (a == A or not B)) or (not arr[i] and A):
            A -= 1
        elif arr[i]:
            B -= 1
            A += 1
        else:
            B -= 1
    return 0


main()
