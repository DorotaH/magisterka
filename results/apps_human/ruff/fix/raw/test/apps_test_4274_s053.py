def main():
    N,M = list(map(int,input().split()))
    if M == N:
        return 'Yes'
    return 'No'

print(main())
