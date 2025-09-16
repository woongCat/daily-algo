class Stack:
    def __init__(self):
        self.items = []

    def push(self, val):
        self.items.append(val)

    def pop(self):
        try:
            return self.items.pop()
        except IndexError:
            print("Stack is empty")

    def top(self):
        try:
            return self.itmes[-1]
        except IndexError:
            print("Stack is empty")

    def __len__(self):  # len()으로 호출하면 stack의 item 수 변환
        return len(self.items)

S = Stack()
S.push(10)
S.push(2)
print(S.pop())
print(len(S))