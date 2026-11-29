class MinStack:
    def __init__(self):

        self.stack = []
        self.minstack = []

    def push(self, val: int):

        if not self.minstack or val <= self.minstack[-1]:
            self.minstack.append(val)
            # print(f"Push : minStack = {self.minstack}")

        self.stack.append(val)

    def pop(self):

        removed = self.stack.pop()

        if removed == self.minstack[-1]:
            self.minstack.pop()
            # print(f"Pop : minStack = {self.minstack}")

    def top(self):

        return self.stack[-1]

    def getMin(self):

        return self.minstack[-1]
