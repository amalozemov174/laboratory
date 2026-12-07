#3.* Напишите функцию, которая "вращает" очередь по кругу на N элементов.
def moveQueue(N, myQueue):
    if N > myQueue.size():
        return None
    tmp = []
    for i in range(N):
        tmp.append(myQueue.dequeue())
    for i in range(N):
        myQueue.enqueue(tmp.pop(0))
        
#4.* Реализуйте очередь с помощью двух стеков.        
class Stack:
    def __init__(self):
        self.stack = []

    def size(self):
        return len(self.stack)

    def pop(self):
        if self.size() == 0:
            return None
        return self.stack.pop()

    def push(self, value):
        self.stack.append(value)

    def peek(self):
        if self.size() == 0:
            return None
        return self.stack[self.size() - 1]

class Queue:
    def __init__(self):
        self.s1 = Stack()
        self.s2 = Stack()

    def enqueue(self, item):    
        self.s1.push(item)

    def dequeue(self):
        if self.s1.size() == 0:
            return None
        for i in range(self.s1.size()):    
             self.s2.push(self.s1.pop())
        res = self.s2.pop()
        for i in range(self.s2.size()):    
             self.s1.push(self.s2.pop())
        return res

    def size(self):
        return self.s1.size()
		
#5.* Добавьте функцию, которая обращает все элементы в очереди в обратном порядке.		
def reverseQueue(myQueue):
    tmp = []
    while myQueue.size() > 0:    
        tmp.append(myQueue.dequeue())
    for i in range(len(tmp) - 1, -1, -1):    
        myQueue.enqueue(tmp[i])  

# 6.* Реализуйте круговую (циклическую буферную) очередь 
# статическим массивом фиксированного размера. 
# Добавьте ей метод проверки, 
# полна ли она (при этом добавление новых элементов невозможно).
# Обеспечьте эффективное управление 
# указателями начала и конца очереди в рамках массива, 
# чтобы избежать неоправданных сдвигов данных.

class Queue:
    def __init__(self):
        self.head = 0
        self.tail = 0
        self.count = 0
        self.max_size = 5
        self.queue = self.filArr()
        
    def filArr(self):
        tmp = []
        for i in range(self.max_size):
            tmp.append(None)
        return tmp
        
    def isFull(self):
        if self.count == self.max_size:
            return True
        return False    

    def enqueue(self, item):
        if self.isFull():
            raise IndexError(f"Size more than {self.max_size}")
        self.queue[self.tail % self.max_size] = item
        self.count += 1
        self.tail += 1 

    def dequeue(self):
        if self.size() == 0:
            return None
        else:
            tmp = self.queue[self.head % self.max_size]
            self.queue[self.head % self.max_size] = None
            self.count -= 1
            self.head += 1
            return tmp

    def size(self):
        return self.count

"рефлексия"
6. Динамический массив на основе банковского метода.
В общем мое решение соответсвует эталонному
7. Многомерный динамический массив.
У меня отличается от эталонного решения тем, что реализовал вложенные динамические массивы. Мой способ работает медленне, так для получения доступа к данным необходимо обойти все массивы		
