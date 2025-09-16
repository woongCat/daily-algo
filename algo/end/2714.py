import sys

n = int(input())

def encode_message():
    r,c,message = map(int,input().split())
    message = str(message)
    arr = [message[i-c:i] for i in range(r-1,len(message),r)]
    print(arr)
    
if __name__ == '__main__':
    encode_message()