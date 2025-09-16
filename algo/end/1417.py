n = int(input())

dasom = int(input())
if n == 1:
    print(0)
else:
    votes = []
    for _ in range(n-1):
        vote_size = int(input())
        if vote_size >= dasom:
            votes.append(vote_size)
    if votes:
        count = 0
        while True:
            dasom += 1
            votes[votes.index(max(votes))] -= 1
            count += 1
            if dasom > max(votes):
                break
        print(count)
    else:
        print(0)
