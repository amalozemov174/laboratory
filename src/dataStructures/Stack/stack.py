class Stack:
    def __init__(self):
        self.stack = []

    def size(self):
        return len(self.stack)

#1. Подберите подходящую динамическую структуру данных для хранения стека. Реализуйте методы size(), pop(), push() и peek().  
    def pop(self):
        if self.size() == 0:
            return None
        else:
            return self.stack.pop()

    def push(self, value):
        self.stack.append(value)

    def peek(self):
        if self.size() == 0:
            return None
        else:
            return self.stack[self.size() - 1]

#2. Переделайте реализацию стека так, чтобы она работала не с хвостом списка как с верхушкой стека, а с его головой.            
class HeadStack(Stack):
    
    def pop(self):
        if self.size() == 0:
            return None
        return self.stack.pop(0)

    def push(self, value):
        self.stack.insert(0, value)

    def peek(self):
        if self.size() == 0:
            return None
        return self.stack[0]  

#3. Не запуская программу, скажите, как отработает такой цикл?
#while stack.size() > 0:
#    print(stack.pop())
#    print(stack.pop())      
# Если stack содердит элементы то попадет внутрь цикла, иначе не попадет в цикл. Если мы попали внутрь цикла, то дважды напечатаются значения из стека, при условии, что в стеке есть элементы, если элеметов нет, то будет выведено None

#4. Оцените меру сложности для операций pop и push.
#Для обоих методов сложность O(1), т.к. время доступа к последнесу элементу и свтавку в конец стека постоянно и независит от размера стека, сдвигать элементы не нужно