N,M,a,K = map(int,input().split())

if M == 1:
    print(a, a)
else:
    if N-1 <= a-K:
        max_score = N
    else:
        max_score = a - K + 1
    min_score = (a-K)//M + 1
    if (a-K)%M != 0:
        min_score += 1
        
    print(max_score, min_score)