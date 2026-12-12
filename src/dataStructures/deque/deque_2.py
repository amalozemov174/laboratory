#7.3.* Напишите функцию, которая с помощью deque проверяет, является ли некоторая строка палиндромом (читается одинаково слева направо и справа налево).

def isPalidrom(myString):
    if len(myString) == 0:
        return True
    tempDeque = Deque()
    for i in range(len(myString)):
        if myString[i] == ' ':
            continue
        tempDeque.addTail(myString[i])
    while tempDeque.size() > 1:
        tmp1 = tempDeque.removeTail()
        tmp2 = tempDeque.removeFront()
        if tmp1 != tmp2:
            return False
    return True 

#7.4.* Напишите метод, который возвращает минимальный элемент деки за O(1).
class Deque:
    def __init__(self):
        self.deque = []
        self.min_elems = []

    def addFront(self, item):
        if len(self.min_elems) == 0:
            self.min_elems.insert(0, item)
        elif item <= self.min_elems[0]:
            self.min_elems.insert(0, item)    
        self.deque.insert(0, item)

    def addTail(self, item):
        while len(self.min_elems) > 0 and self.min_elems[len(self.min_elems) - 1] > item:
            self.min_elems.pop()
        self.min_elems.append(item)    
        self.deque.append(item)

    def removeFront(self):
        if self.size() == 0:
            return None
        res = self.deque.pop(0)
        if res == self.min_elems[0]:
            self.min_elems.pop(0)                
        return res

    def removeTail(self):
        if self.size() == 0:
            return None
        res = self.deque.pop()
        if res == self.min_elems[len(self.min_elems) - 1]:
            self.min_elems.pop()                
        return res    

    def size(self):
        return len(self.deque)
        
    def minElement(self):
        if len(self.min_elems) == 0:
            return None
        return self.min_elems[0]

#7.5.* Реализуйте двустороннюю очередь с помощью динамического массива. 
#Методы добавления и удаления элементов с обоих концов деки 
#должны работать за амортизированное время o(1).
class Deque:
    def __init__(self):
        self.deque_head = []
        self.deque_tail = []

    def addFront(self, item):
        self.deque_head.append(item)

    def addTail(self, item):
        self.deque_tail.append(item)

    def removeFront(self):
        if self.size() == 0:
            return None
        if len(self.deque_head) == 0:
            self.deque_head = self.deque_tail[:(len(self.deque_tail) + 1) // 2]
            self.deque_head.reverse()
            self.deque_tail = self.deque_tail[(len(self.deque_tail) + 1) // 2:len(self.deque_tail)]
        return self.deque_head.pop()

    def removeTail(self):
        if self.size() == 0:
            return None
        if len(self.deque_tail) == 0:
            self.deque_tail = self.deque_head[:(len(self.deque_head) + 1) // 2]
            self.deque_tail.reverse()
            self.deque_head = self.deque_head[(len(self.deque_head) + 1) // 2:]
        return self.deque_tail.pop()

    def size(self):
        return len(self.deque_head) + len(self.deque_tail)

# 7.6.* Напишите автономную функцию, которая проверяет правильность 
#расстановки (баланс) скобок в символьном (например, арифметическом) 
#выражении. Оно подаётся на вход функции как строка, например "(())}{(" 
#или "[]({})". Алгоритм должен обрабатывать и учитывать круглые (), 
#квадратные [] и фигурные {} скобки. 
#Строка всегда корректна: содержит только скобки указанных типов. 
#Алгоритм должен работать за O(N), где N -- длина выражения.
# Внутри этой функции используйте стек.
def isBalancedDiff(symbols_str):
    s1 = []
    res = True
    for c in symbols_str:
        if c == '(':
            s1.append(c)
            continue
        elif c == '{':
            s1.append(c)
            continue
        elif c == '[':
            s1.append(c)
            continue
        if len(s1) == 0:
            return False
        tmp = s1.pop()
        if tmp == '(' and c == ')':
            continue
        elif tmp == '{' and c == '}':
            continue
        elif tmp == '[' and c == ']':
            continue
        else:
            return False
    if len(s1) == 0:
        res = True
    else:
        res = False
    return res

рефлексия
4. Баланс открывающих и закрывающих скобок.
5. Баланс открывающих и закрывающих скобок трёх типов.
В общем решено верно, выполнил по пунктам

6. Текущий минимальный элемент в стеке за O(1).
Общая задумка соответствует эталонному решению, но в моем решении если элемент больше минимума то добавляется последний минимальный элемент

7. Среднее значение всех элементов в стеке за O(1).
В общем решено как в эталонном решении

8. Постфиксная запись выражения.
получается мое решение на эталонно, т.к. использовал копирование для каждой операции
