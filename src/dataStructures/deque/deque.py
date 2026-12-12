#6. Двусторонняя очередь (deque)

class Deque:
    def __init__(self):
        self.deque = []

    def addFront(self, item):
        self.deque.insert(0, item)

    def addTail(self, item):
        self.deque.append(item)

    def removeFront(self):
        if self.size() == 0:
            return None
        return self.deque.pop(0)

    def removeTail(self):
        if self.size() == 0:
            return None
        return self.deque.pop()

    def size(self):
        return len(self.deque)

#7.1. Почему и как будет различаться мера сложности для addHead/removeHead и addTail/removeTail?
#Для моей реализации через динамический список
#addTail/removeTail выполняются за константное O(1) т.к. при удалении и добавлении в конец списка никаких манипуляций со списком не происходит(элементы не сдвигаются),иногда время тратится на изменение(сжатие/расширение) динамического массива, но это не влияет на амортизированное время выполнения O(1)
#addHead/removeHead выполняются за O(n), т.к. при добавлении или удалении из начала списка необходимо сдвинуть все элемтны динамического массива  