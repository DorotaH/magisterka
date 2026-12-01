N, As = list(map(int, input().split())), list(map(int, input().split()))

added, xored = As[0] + As[1], 0
for A in As[2:]:
    xored ^= A

anded = added - xored
if not anded % 2 == 1:
    anded >>= 1
else:
    print((-1))
    return

left_stones_l_A0 = ""  # <= A[0] for sure.
left_stones_e_A0 = ""  # not sure if this is <= A[0].
for i, (a, x) in enumerate(zip(format(anded, "045b"), format(xored, "045b")), 0):
    if not x == "0":
        if a == "0":
            if int(left_stones_l_A0 + "1" + "1" * (44 - i), base=2) <= As[0]:
                left_stones_l_A0 += "1"
            else:
                left_stones_l_A0 += "0"
            if int(left_stones_e_A0 + "1" + "1" * (44 - i), base=2) <= As[0]:
                left_stones_e_A0 += "1"
                left_stones_l_A0 = left_stones_e_A0
            elif int(left_stones_e_A0 + "1" + "0" * (44 - i), base=2) <= As[0]:
                left_stones_l_A0 = left_stones_e_A0 + "0"
                left_stones_e_A0 += "1"
            elif int(left_stones_e_A0 + "0" + "0" * (44 - i), base=2) <= As[0]:
                left_stones_e_A0 += "0"
            else:
                left_stones_e_A0 = left_stones_l_A0
        else:
            print((-1))
            return
    else:
        if a == "0":
            left_stones_l_A0 += "0"
            left_stones_e_A0 += "0"
        else:
            left_stones_l_A0 += "1"
            left_stones_e_A0 += "1"

ans = (
    As[0] - int(left_stones_e_A0, base=2)
    if int(left_stones_e_A0, base=2) <= As[0]
    else As[0] - int(left_stones_l_A0, base=2)
)

if not 0 <= ans < As[0]:
    print((-1))
else:
    print(ans)
