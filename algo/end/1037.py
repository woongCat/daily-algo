import sys

input = sys.stdin.readline

def cal_time():
    start_hour, start_minute, start_second, end_hour, end_minute, end_second = map(int,input().split())
    second = end_second - start_second
    minute = end_minute - start_minute
    hour = end_hour - start_hour
    
    if second < 0:
        minute -= 1
        second += 60
    if minute < 0:
        hour -= 1
        minute += 60
    print(hour,minute,second)
    
if __name__ == '__main__':
    for _ in range(3):
        cal_time()