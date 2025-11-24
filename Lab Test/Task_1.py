class Stack:
    """Simple LIFO stack with push, pop and peek."""

    def __init__(self):
        self._data = []

    def push(self, item):
        """Push an item onto the stack."""
        self._data.append(item)

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if not self._data:
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"Stack({self._data!r})"

# Simple demonstration
if __name__ == "__main__":
    s = Stack()
    s.push(1)
    s.push(2)
    print("stack:", s)          # Stack([1, 2])
    print("peek:", s.peek())    # 2
    print("pop:", s.pop())      # 2
    print("size:", s.size())    # 1

    # Edge cases
    s.pop()  # now empty
    try:
        s.pop()
    except IndexError as e:
        print("pop error:", e)

    try:
        s.peek()
    except IndexError as e:
        print("peek error:", e)