class HashTable:
    
    def __init__(self, sz, stp):
        self.size = sz
        self.step = stp
        self.slots = [None] * self.size

    def hash_fun(self, value):
        sums = 0
        value_b = value.encode("utf-8")        
        for i in range(len(value_b)):
            sums += value_b[i]
        return sums % self.size

    def seek_slot(self, value):
        if self.slots[self.hash_fun(value)] == None:
            return self.hash_fun(value)
        count = 0
        index = self.hash_fun(value)
        while count < self.size:
            count += 1
            index += self.step
            if self.slots[index % self.size] == None:
                return index % self.size
        return None

    def put(self, value):
        tmp = self.seek_slot(value)
        if tmp == None:
            return None
        self.slots[tmp] = value     
        return tmp

    def find(self, value):
        if self.slots[self.hash_fun(value)] == value:
            return self.hash_fun(value)
        count = 0
        index = self.hash_fun(value)
        while count < self.size:
            count += 1
            index += self.step
            if self.slots[index % self.size] == value:
                return index % self.size
        return None
