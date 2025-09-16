import sys

input = sys.stdin.readline

def choose_winner(i):
    gandalf = list(map(int,input().strip().split()))
    sauron = list(map(int,input().strip().split()))
    gandalf_species = [1,2,3,3,4,10]
    sauron_species = [1,2,2,2,3,5,10]
    gandalf = sum([g * s for g,s in zip(gandalf, gandalf_species)])
    sauron = sum([g * s for g,s in zip(sauron, sauron_species)])

    if gandalf > sauron:
        print(f"Battle {i}: Good triumphs over Evil")
    elif gandalf == sauron:
        print(f"Battle {i}: No victor on this battle field")
    elif gandalf < sauron:
        print(f"Battle {i}: Evil eradicates all trace of Good")

n = int(input())
for i in range(1,n+1):
    choose_winner(i)

