import sys

input = sys.stdin.readline

d = {"A":3, "B":2, "C":1, "D":2, "E":3,
     "F":3, "G":2, "H":3, "I":3, "J":2,
     "K":2, "L":1, "N":2, "M":2, "O":1,
     "P":2, "Q":2, "R":2, "S":1, "T":2,
     "U":1, "V":1, "W":1, "X":2, "Y":2, "Z":1}

A = list(input().strip())
B = list(input().strip())

lst = []

for a,b in zip(A,B):
     lst.append(d[a])
     lst.append(d[b])

for j in range(len(A)+len(B)-2):
     for i in range(len(lst) - 1):
          lst[i] = (lst[i] + lst[i+1])%10
     lst.pop()
     
print(''.join(map(str,lst)))