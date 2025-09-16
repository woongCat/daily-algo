import sys

input = sys.stdin.readline

def len_word(n):
    res = len(n)+1
    d = {'0':4,'1':2}
    for w in n:
        if d.get(w):
            res += d[w]
        else:
            res += 3
    print(res)
    return

while True:
    n = input().strip()
    if n == '0':
        break
    else:
        len_word(n)
    