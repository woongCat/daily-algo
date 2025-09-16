import sys

input = sys.stdin.readline

n = int(input())
attack = list(map(int,input().split()))
evade = list(map(int,input().split()))
delta = list(map(lambda x : int(x.replace(".","")),input().split()))

adrenaline = 0

for a,e,d in zip(attack, evade, delta):
    attack_first = int(a*d/10) - e
    evade_first = a - int(e*d/10)
    
    adrenaline += max(attack_first, evade_first) 
        
print(adrenaline)