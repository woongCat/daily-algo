# 단어 뒤집기

def main():
    T=int(input())

    for _ in range(T):
        sentence = input().split()
        switch = []
        for word in sentence:
            switch.append(word[::-1])
        print(" ".join(switch))
        
if __name__ == "__main__":
    main()