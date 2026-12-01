def main():
    N = int(input())
    L = [2, 1]
    L.extend(L[i - 1] + L[i] for i in range(1, N))
    print(L[-1])


main()
