def get_pact_last_num():
    lst = [1]
    num = 1
    for i in range(1,1002):
        num *= i
        while num%10 == 0: # num에 0이 붙어 있는 것을 확인
            num //= 10 # num에 붙어 있는 0 제거
        num %= 10000  # **최대 5자리 유지** (정확도 보장)
        lst.append(num%10)
    return lst

def get_pact_last_num_to_str():
    lst = [1]
    num = 1
    for i in range(1,1002):
        num *= i
        lst.append(str(num).strip('0')[-1])
    return lst

if __name__ == "__main__":
    t = int(input())
    lst = get_pact_last_num_to_str() # 미리 리스트 가져오기
    for _ in range(t):
        p = int(input())
        print(lst[p])
