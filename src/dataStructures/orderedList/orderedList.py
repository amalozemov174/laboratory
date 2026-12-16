#7. Упорядоченный список
class Node:
#1. Дополнительную опцию asc в конструкторе OrderedList, которая указывает, по возрастанию (True) или по убыванию (False) должны храниться элементы в массиве.
#Эту опцию сделайте приватной -- изменять её можно только в конструкторе и методе очистки clean().    
    def __init__(self, v):
        self.value = v
        self.prev = None
        self.next = None

class OrderedList:
    def __init__(self, asc):
        self.head = None
        self.tail = None
        self.__ascending = asc

#2. Метод сравнения двух значений compare()
    def compare(self, v1, v2):
        if v1 < v2:
            return -1
        elif v1 == v2:
            return 0
        elif v1 > v2:     
            return 1
        
#3. Добавление нового элемента по значению add() с единственным параметром -- новым добавляемым значением (новый узел для него создавайте внутри метода add)
    def add(self, value):
        n = Node(value)
        next_node = self.head
        if next_node == None:
            self.head = n
            self.tail = n
            return
        while next_node != None:
            if self.compare(value, next_node.value) == -1 and self.__ascending == True or self.compare(value, next_node.value) == 0 or self.compare(value, next_node.value) == 1 and self.__ascending == False:
                if next_node.prev == None:
                    next_node.prev = n
                    n.next = next_node
                    self.head = n
                    return
                else:                                    
                    tmp_node = next_node.prev
                    tmp_node.next = n
                    n.next = next_node
                    next_node.prev = n
                    n.prev = tmp_node
                    return
            elif self.compare(value, next_node.value) == 1 and self.__ascending == True or self.compare(value, next_node.value) == -1 and self.__ascending == False:
                if next_node.next == None:
                    next_node.next = n
                    n.prev = next_node
                    self.tail = n
                    return
            next_node = next_node.next

#4. Удаление самого первого (одного) элемента по значению: delete(), независимо от того, сколько одинаковых элеметнов по значению.
    def delete(self, val):
        node = self.head
        prev_node = None
        while node is not None:
            if self.compare(node.value, val) == 0:
                if node.prev == None:
                    if node.next == None:
                        self.tail = None
                    else:
                        node.next.prev = None    
                    self.head = node.next                    
                    node = node.next
                    return
                elif node.next == None:    
                    node.prev.next = None
                    self.tail = node.prev
                    tmp = node
                    node = node.next
                    tmp.prev = None
                    tmp.next = None
                    return
                else:
                    tmp = node
                    node.prev.next = node.next
                    node.next.prev = node.prev
                    node = node.next
                    tmp.prev = None
                    tmp.next = None
                    return
            else:       
                prev_node = node       
                node = node.next            
        return None

#6. Переделайте функцию поиска элемента по значению с учётом признака упорядоченности 
# и возможности раннего прерывания поиска, если найден заведомо больший или меньший элемент, 
# нежели искомый. Оцените сложность операции поиска, изменилась ли она?
    def find(self, val):
        node = self.head   
        while node is not None:
            if self.compare(node.value, val) == 0:
                return node
            if self.compare(node.value, val) == 1 and self.__ascending == True or self.compare(node.value, val) == -1 and self.__ascending == False:
                return None
            node = node.next
        return None
# В моей реализации сложность поиска OrderedList O(n) и для LinkedList2 такая-же сложность поиска    

    def clean(self, asc):
        self.__ascending = asc
        self.head = None
        self.tail = None

    def len(self):
        res = 0
        node = self.head
        while node is not None:
            res += 1
            node = node.next
        return res

    def get_all(self):
        r = []
        node = self.head
        while node != None:
            r.append(node)
            node = node.next
        return r

#5. Создайте OrderedStringList -- наследник текущего класса, 
# который будет упорядоченно хранить строки. 
# Для этого переопределите в нём метод сравнения значений -- он должен сравнивать строки, 
# очищенные от начальных и конечных пробелов.
class OrderedStringList(OrderedList):
    def __init__(self, asc):
        super(OrderedStringList, self).__init__(asc)

    def compare(self, v1, v2):
        v1_filtered = v1.strip()
        v2_filtered = v2.strip()
        return super().compare(v1_filtered, v2_filtered)