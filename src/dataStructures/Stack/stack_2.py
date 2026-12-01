#5.* Напишите функцию, которая получает на вход строку, состоящую из открывающих и закрывающих скобок (например, "(()((())()))" или "(()()(()") и, используя только стек и оператор цикла, определите, сбалансированы ли скобки в этой строке. Сбалансированной считается последовательность, в которой каждой открывающей обязательно соответствует закрывающая, а каждой закрывающей -- открывающая скобки, то есть последовательности "())(" , "))((" или "((())" будут несбалансированы.
def isBalanced(symbols_str):
    s1 = Stack()
    res = True
    for c in symbols_str:
        if c == '(':
            s1.push(c)
            continue
        if s1.size() == 0:
            return False
        s1.pop()
    if s1.size() == 0:
        res = True
    else:
        res = False
    return res

#6.* Расширьте фукнцию из предыдущего примера, если скобки могут быть трех типов: (), {}, [].
def isBalancedDiff(symbols_str):
    s1 = Stack()
    res = True
    for c in symbols_str:
        if c == '(':
            s1.push(c)
            continue
        elif c == '{':
            s1.push(c)
            continue
        elif c == '[':
            s1.push(c)
            continue
        if s1.size() == 0:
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
    if s1.size() == 0:
        res = True
    else:
        res = False
    return res 

#7.* Добавьте в стек функцию, возвращающую текущий минимальный элемент в нём за O(1) (подсказка: используйте второй стек).
class Stack:
    def __init__(self):
        self.stack = []
        self.stack_min = []

    def size(self):
        return len(self.stack)

    def pop(self):
        if self.size() == 0:
            return None
        else:
            self.stack_min.pop()
            return self.stack.pop()

    def push(self, value):
        if self.size() == 0:
            self.stack_min.append(value)
        elif value < self.stack_min[self.size() - 1]:
            self.stack_min.append(value)
        else:
            self.stack_min.append(self.stack_min[self.size() - 1])
        self.stack.append(value)

    def peek(self):
        if self.size() == 0:
            return None
        else:
            return self.stack[self.size() - 1]
            
    def minVal(self):
        if len(self.stack_min) == 0:
            return None
        return self.stack_min[len(self.stack_min) - 1]	

#8.* Добавьте в стек функцию, которая возвращает среднее значение всех элементов в стеке. Она должна выполняться за O(1).
class Stack:
    def __init__(self):
        self.summ = 0
        self.stack = []
        self.stack_min = []

    def size(self):
        return len(self.stack)

    def pop(self):
        if self.size() == 0:
            return None
        else:
            self.summ -= self.stack[self.size() - 1]
            self.stack_min.pop()
            return self.stack.pop()

    def push(self, value):
        if self.size() == 0:
            self.stack_min.append(value)
        elif value < self.stack_min[self.size() - 1]:
            self.stack_min.append(value)
        else:
            self.stack_min.append(self.stack_min[self.size() - 1])
        self.summ += value
        self.stack.append(value)

    def peek(self):
        if self.size() == 0:
            return None
        else:
            return self.stack[self.size() - 1]
            
    def minVal(self):
        if len(self.stack_min) == 0:
            return None
        return self.stack_min[len(self.stack_min) - 1]
        
    def avgVal(self):
        if self.size() == 0:
            return None
        return self.summ / self.size()  

#9*. Постфиксная запись выражения -- это запись, в которой порядок вычислений определяется не скобками и приоритетами, а только позицией элемента в выражении. Например, в выражениях разрешено использовать целые числа и операции + и * . Тогда выражение
def postFix(stack):
    res = 0
    s1 = Stack()
    while stack.size() > 0:
        el = stack.pop()
        if el == '+':
            tmp1 = s1.pop()
            tmp2 = s1.pop()
            tmp3 = int(tmp1) + int(tmp2)
            s1.push(tmp3)
        elif el == '*':     
            tmp1 = s1.pop()
            tmp2 = s1.pop()
            tmp3 = int(tmp1) * int(tmp2)
            s1.push(tmp3)
        elif el == '=':
            return s1.pop()
        else:
            s1.push(el)