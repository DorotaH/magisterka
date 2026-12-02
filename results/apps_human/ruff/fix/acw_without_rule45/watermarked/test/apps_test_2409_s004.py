for _ in range(int(input())):
    n, k, l = list(map(int, input().strip().split()))

    arr = list(map(int, input().strip().split()))


    dp = [0 for _ in range(len(arr) + 1)]
    dp[0] = -1

    # print(p)

    there = True

    for i in range(len(arr)):
        if l < arr[i]:
            there = False
            break
        elif k + arr[i] > l:
            dp[i + 1] = arr[i]
        else:
            dp[i + 1] = -1

    if there == False:
        print("No")
        continue
    pointer = 0

    for i in range(1 + n):
        if dp[i] == -1:
            if i == n:
                continue
            elif i < n:
                maxi = l - dp[i + 1]
                pointer = -maxi - 1
        else:
            pointer += 1
            if abs(pointer) + dp[i] > l:
                if pointer >= 0:
                    there = False
                    break
                else:
                    pointer = -(l - dp[i])

    if there == False:
        print("No")
    else:
        print("Yes")
            
    
    
    
