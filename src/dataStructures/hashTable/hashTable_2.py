#3.* Реализуйте динамическую хэш-таблицу, 
#которая автоматически удваивает свой размер, 
#если уровень заполненности превышает заданный порог (например, 75%).
class HashTable:
    
    def __init__(self, sz, stp):
        self.count = 0
        self.size = sz
        self.step = stp
        self.slots = [None] * self.size

    def hash_fun(self, value):
        # в качестве value поступают строки!
        # всегда возвращает корректный индекс слота
        sums = 0
        value_b = value.encode("utf-8")        
        for i in range(len(value_b)):
            sums += value_b[i]
        return sums % self.size

    def seek_slot(self, value):
        # находит индекс пустого слота для значения, или None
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
         # записываем значение по хэш-функции         
         # возвращается индекс слота или None,
         # если из-за коллизий элемент не удаётся
         # разместить
        if self.count > len(self.slots) * 0.75:
            self.size = self.size * 2
            new_array = [None] * self.size
            old_arr = self.slots
            self.slots = new_array
            for i in range(len(old_arr)):
                if old_arr[i] is not None:
                    tmp1 = self.seek_slot(old_arr[i])
                    self.slots[tmp1] = old_arr[i]          
        tmp = self.seek_slot(value)
        if tmp == None:
            return None
        self.slots[tmp] = value
        self.count += 1
        return tmp

    def find(self, value):
         # находит индекс слота со значением, или None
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


#4.* Реализуйте хэш-таблицу, которая использует несколько хэш-функций для каждой операции вставки, чтобы уменьшить вероятность коллизий. Проанализируйте, как это влияет на производительность и вероятность коллизий.		
class HashTable:
    
    def __init__(self, sz, stp):
        self.size = sz
        self.step = stp
        self.slots = [None] * self.size

    def hash_fun(self, value):
        # в качестве value поступают строки!
        # всегда возвращает корректный индекс слота
        sums = 0
        value_b = value.encode("utf-8")        
        for i in range(len(value_b)):
            sums += value_b[i]
        return sums % self.size
    
    def hash_fun2(self, value):
        sums = 0
        value_b = value.encode("utf-8")        
        for i in range(len(value_b)):
            sums += value_b[i]
            sums *= 17
        return 1 + (sums % (self.size - 1))    

    def seek_slot(self, value):
        if self.slots[self.hash_fun(value)] == None:
            return self.hash_fun(value)
        count = 0
        index = self.hash_fun(value)
        step = self.hash_fun2(value)
        while count < self.size:
            count += 1
            if self.slots[(index +  count * step) % self.size] == None:
                return (index +  count * step) % self.size
        return None

    def put(self, value):
         # записываем значение по хэш-функции         
         # возвращается индекс слота или None,
         # если из-за коллизий элемент не удаётся
         # разместить
        tmp = self.seek_slot(value)
        if tmp == None:
            return None
        self.slots[tmp] = value     
        return tmp

    def find(self, value):
        index = self.hash_fun(value)
        step = self.hash_fun2(value)
        count = 0
        if self.slots[(index +  count * step) % self.size] == value:
            return self.hash_fun(value)
        while count < self.size:
            count += 1
            if self.slots[(index +  count * step) % self.size] == value:
                return (index +  count * step) % self.size
        return None
         
#5.* Организуйте ddos-атаку на вашу исходную хэш-таблицу -- с помощью специально сгенерированных ключей, вызывающих большое число коллизий. Затем модифицируйте хэш-таблицу для защиты от таких атак (например, посолите).		 
import random
class HashTable:
    
    def __init__(self, sz, stp):
        self.size = sz
        self.step = stp
        self.slots = [None] * self.size
        self.salt = random.randint(1, 999999)

    def hash_fun(self, value):
        sums = self.salt
        value_b = value.encode("utf-8")        
        for i in range(len(value_b)):
            sums = (sums * 15) + value_b[i]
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

def ddos_hash(myHashTable):
    ddos_arr = []
    for i in range(1, myHashTable.size + 1):
        ddos_arr.append('d' * (i * myHashTable.size))
    for i in range(len(ddos_arr)):
        myHashTable.put(ddos_arr[i]) 
        
ht = HashTable(17, 3)
ddos_hash(ht)

# рефлексия

# 4. Проверка строки на палиндром.
# В общем решено верно

# 5. Минимальный элемент деки за O(1).
# В общем решено верно

# 6. Двусторонняя очередь на базе динамического массива.
# По результату решено верно, были использованы стандартные списки вместо ранее разработанного динамического массива
