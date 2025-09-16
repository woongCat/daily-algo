class Queue:
    def __init__(self):
        self.items = []
        self.front_index = 0
        
    def enqueue(self, value):
        self.items.append(value)
        
    def dequeue(self):
        if self.front_index == len(self.items):
            print("Queue is Empty")
        else:
            # 실제로 없앤 건 아니지만 없앤 걸 흉내냄
            x = self.items[self.front_index]
            self.front_index += 1
            return x
            