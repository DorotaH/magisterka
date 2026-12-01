def count_biscuits_num() -> int:
    after_a_sec, making_per_a, until_sec = map(int, input().split())
    limited_time = 0.5 + float(until_sec)
    spent_time = after_a_sec
    total_making = 0

    while True:
        if spent_time <= limited_time:
            total_making += making_per_a
            spent_time += after_a_sec
        else:
            return total_making


print(count_biscuits_num())
