class MinStack:


    def __init__(self):
        self.stack = []
        self.mins = []
        self.currentIndex = -1

    def push(self, val: int) -> None:
        self.currentIndex += 1
        self.stack.append(val)
        
        if not len(self.mins): 
            self.mins.append(0)
        elif val < self.stack[self.mins[-1]]: 
            self.mins.append(self.currentIndex)

    def pop(self) -> None:
        if self.currentIndex == -1: return 

        if self.mins[-1] == self.currentIndex:
            self.mins.pop()
        self.stack.pop()
        self.currentIndex -= 1

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.stack[self.mins[-1]]
        
