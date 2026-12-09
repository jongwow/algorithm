import random


class RandomizedSet1:

    def __init__(self):
        self.vals = {}

    def insert(self, val: int) -> bool:
        exist = val in self.vals
        self.vals[val] = True
        return not exist

    def remove(self, val: int) -> bool:
        exist = val in self.vals
        if exist:
            del self.vals[val]
        return exist

    def getRandom(self) -> int:
        keys = list(self.vals.keys())
        return keys[random.randrange(len(keys))]


class RandomizedSet2:

    def __init__(self):
        self.vals = {}
        self.valArray = []
        self.len = 0

    def insert(self, val: int) -> bool:
        exist = val in self.vals
        if not exist:
            self.len += 1
            self.vals[val] = True
            self.valArray.append(val)
        return not exist

    def remove(self, val: int) -> bool:
        exist = val in self.vals
        if exist:
            del self.vals[val]
            self.valArray.remove(val)
            self.len -= 1
        return exist

    def getRandom(self) -> int:
        return self.valArray[random.randrange(self.len)]


class RandomizedSet:

    def __init__(self):
        self.vals = {}
        self.valArray = []

    def insert(self, val: int) -> bool:
        exist = val in self.vals
        if exist:
            return False
        self.vals[val] = len(self.valArray)
        self.valArray.append(val)
        return not exist

    def remove(self, val: int) -> bool:
        exist = val in self.vals
        if not exist:
            return False
        idx = self.vals[val]

        if idx < len(self.valArray)-1:
            tail = self.valArray[-1]
            self.valArray[idx] = tail
            self.vals[tail] = idx
        del self.vals[val]
        del self.valArray[-1]
        return exist

    def getRandom(self) -> int:
        return self.valArray[random.randrange(len(self.valArray))]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# obj.insert(1)
# obj.remove(2)
# obj.insert(2)
# obj.getRandom()
# param_2 = obj.remove(2)
# param_3 = obj.getRandom()
