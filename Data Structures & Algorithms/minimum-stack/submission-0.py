class MinStack:

    def __init__(self):
        self.stack = [] # defining 2 stacks 
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val) # append value into stack
        val = min(val, self.minStack[-1] if self.minStack else val) # fetch the minimum between current value and top element of minStack
        self.minStack.append(val) # append the minimum value to minStack

    def pop(self) -> None:
        self.stack.pop() # pop top element from stack
        self.minStack.pop() # pop top element from minStack

    def top(self) -> int:
        return self.stack[-1] # return top element from stack

    def getMin(self) -> int:
        return self.minStack[-1] # return top element from minStack
        
