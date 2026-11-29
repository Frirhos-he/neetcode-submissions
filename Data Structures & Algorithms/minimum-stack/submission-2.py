class MinStack:

    def __init__(self):
        self.stack = []
        self.min_value = None

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.min_value = min(self.min_value, val) if self.min_value is not None else val

    def pop(self) -> None:
        if self.stack == []:
            return

        val = self.stack.pop()
        if val == self.min_value:
            self.min_value = min(self.stack) if self.stack else None

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_value
