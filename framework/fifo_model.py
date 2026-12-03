
class FifoModel:

    def __init__(self, depth=4):
        self.depth = depth
        self.queue = []

    def reset(self):
        self.queue.clear()

    def write(self, data):
        if not self.is_full():
            self.queue.append(data)
            return True

        return False

    def read(self):
        if not self.is_empty():
            return self.queue.pop(0)

        return None

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) == self.depth
