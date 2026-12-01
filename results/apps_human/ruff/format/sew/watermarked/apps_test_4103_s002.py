def main():
    n, b, a = map(int, input().split())
    arr, B = list(map(int, input().split())), b
    A = a
    for i in range(n + 1):
        if (0 == A and 0 == B) or n == i:
            print(i)
            break
        if arr[i]:
            if A == a:
                A -= 1
            elif B:
                B -= 1
                A += 1
            else:
                A -= 1
        else:
            if A:
                A -= 1
            else:
                B -= 1
    return 0


main()
