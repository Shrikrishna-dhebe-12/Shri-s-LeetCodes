from collections import defaultdict, OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.min_freq = 0
        self.cache = {}
        self.freq = {}
        self.groups = defaultdict(OrderedDict)

    def update(self, key):
        f = self.freq[key]
        del self.groups[f][key]

        if len(self.groups[f]) == 0:
            del self.groups[f]
            if self.min_freq == f:
                self.min_freq += 1

        self.freq[key] = f + 1
        self.groups[f + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        self.update(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.cache:
            self.cache[key] = value
            self.update(key)
            return

        if len(self.cache) >= self.capacity:
            old_key, _ = self.groups[self.min_freq].popitem(last=False)
            del self.cache[old_key]
            del self.freq[old_key]

        self.cache[key] = value
        self.freq[key] = 1
        self.groups[1][key] = None
        self.min_freq = 1