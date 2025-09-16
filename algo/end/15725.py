p = input()

if p[0] == 'x':
    print(1)
if p[0:2] == '-x':
    print(-1)
else:    
    p = p.split('x')
    if len(p) == 2:
        print(p[0])
    else:
        print(0)
