N, m, M, T, R = map(int,input().split())

time = 0
exercise_time = 0
pulse = m
if M < m + T:
    print(-1)
    exit()
while True:
    time += 1
    if pulse + T <= M:
        pulse += T
        exercise_time += 1
    else:
        pulse -= R
        if pulse <= m:
            pulse = m
    if exercise_time == N:
        print(time)
        break