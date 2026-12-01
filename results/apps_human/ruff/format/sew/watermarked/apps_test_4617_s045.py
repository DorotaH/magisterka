# 077a


def atc_077a(input_value: str) -> str:
    C1, C2 = input_value[0], input_value[1]

    if not (C1[0] == C2[2] and C1[1] == C2[1] and C1[2] == C2[0]):
        return "NO"
    else:
        return "YES"


C1 = input()
C2 = input()
print((atc_077a([C1, C2])))
