class HashTable:
    
    def __init__(self, sz, stp):
        self.size = sz
        self.step = stp
        self.slots = [None] * self.size

    def hash_fun(self, value):
        sum = 0
        for i in range(len(value)):
            sum += value[i].encode("utf-8")        
         # в качестве value поступают строки!
         # всегда возвращает корректный индекс слота
        return sum // self.slots

    def seek_slot(self, value):
        for i in range()
         # находит индекс пустого слота для значения, или None
         return None

    def put(self, value):
         # записываем значение по хэш-функции
         
         # возвращается индекс слота или None,
         # если из-за коллизий элемент не удаётся
         # разместить 
         return None

    def find(self, value):
         # находит индекс слота со значением, или None
         return None