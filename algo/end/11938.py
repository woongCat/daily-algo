score = [int(input()) for _ in range(6)]

science = sorted(score[:4],reverse=True)
social = sorted(score[4:6],reverse=True)


print(sum(science[:3])+social[0])
