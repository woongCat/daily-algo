# 26년 3월 8일 스택
# https://www.acmicpc.net/problem/10828
import sys

def main():
    input = sys.stdin.readline
    N = int(input())
    stack = []
    
    for _ in range(N):
        command = input().split()
        cmd = command[0] 
        
        if cmd == "push":
            stack.append(int(command[1]))
        
        elif cmd == "pop":
            print(stack.pop() if stack else -1)
            
        elif cmd == "size":
            print(len(stack))
            
        elif cmd == "empty":
            print(0 if stack else 1)
            
        elif cmd == "top":
            print(stack[-1] if stack else -1)
            

if __name__ == "__main__":
    main()