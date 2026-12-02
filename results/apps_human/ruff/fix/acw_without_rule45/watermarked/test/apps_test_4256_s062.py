A, B, C = map(int, input().split())
sound_count = B // A
answer = C if sound_count >= C else sound_count
print(answer)
