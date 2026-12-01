for _ in range(int(input())):
    n, x = map(int, input().split())

    s = input()

    pref = [0]

    pref.extend(pref[-1] + 2 * (s[i] == "0") - 1 for i in range(n))
    jump = pref.pop()

    # 	print(pref, jump)

    if jump == 0:
        print((min(pref) <= x <= max(pref)) * -1)
    else:
        tot = sum(
            bool((x - delta) % jump == 0 and 0 <= (x - delta) // jump) for delta in pref
        )
        print(tot)
