from orderedList import OrderedList
from orderedList import Node
#8.* Добавьте метод удаления всех дубликатов из упорядоченного списка.
def delete(val, myOrdereList):
    node = myOrdereList.head
    while node is not None:
        if myOrdereList.compare(node.value, val) == 0:
            if node.prev == None:
                if node.next == None:
                    myOrdereList.tail = None
                    myOrdereList.head = None
                    return
                else:
                    node.next.prev = None    
                    myOrdereList.head = node.next                    
                    node = node.next
            elif node.next == None:    
                node.prev.next = None
                myOrdereList.tail = node.prev
                tmp = node
                node = node.next
                tmp.prev = None
                tmp.next = None
            else:
                tmp = node
                node.prev.next = node.next
                node.next.prev = node.prev
                node = node.next
                tmp.prev = None
                tmp.next = None
        else:              
            node = node.next            
    return None

#9.* Напишите алгоритм слияния двух упорядоченных списков в один, сохраняя порядок элементов. Подумайте, как это сделать наиболее эффективно.
def merge(ordereList1, ordereList2):
    node1 = ordereList1.head
    node2 = ordereList2.head
    node1_order = True
    node2_order = True
    if ordereList1.compare(ordereList1.head.value, ordereList1.tail.value) == 1:
        node1_order = False
        node1 = ordereList1.tail
    if ordereList2.compare(ordereList2.head.value, ordereList2.tail.value) == 1:
        node2_order = False
        node2 = ordereList2.tail
    res = OrderedList(True)
    while node1 is not None and node2 is not None:    
        if res.compare(node1.value, node2.value) == 1:
            res.add(node2.value)
            if node2_order:
                node2 = node2.next
            else:
                node2 = node2.prev    
        else:
            res.add(node1.value)
            if node1_order:
                node1 = node1.next
            else:
                node1 = node1.prev        
    if node1 is None:
        while node2 is not None:
            res.add(node2.value)
            if node2_order:
                node2 = node2.next
            else:    
                node2 = node2.prev                
    else:
        while node1 is not None:
            res.add(node1.value)
            if node1_order:     
                node1 = node1.next
            else:
                node1 = node1.prev    
    return res    
             
#10.* Напишите метод проверки наличия заданного упорядоченного под-списка (параметр метода) в текущем списке.
def findSubList(ordereList, subOrdereList):
    if subOrdereList.len() > ordereList.len():
        return False
    node_main = ordereList.head
    node_sub = subOrdereList.head
    res = True
    tmp = ordereList.head
    while node_main is not None and node_sub is not None: 
        if ordereList.compare(node_main.value, node_sub.value) == 0:
            node_main = node_main.next
            node_sub = node_sub.next
            res = True
        else:
            node_main = tmp.next
            node_sub = subOrdereList.head
            res = False
    if node_sub is not None:
        return False              
    return res

#11.* Добавьте метод, который находит наиболее часто встречающееся значение в списке.
def findFrequent(orderedList):
    dict_val = {}
    node = orderedList.head
    if orderedList.len() == 0:
        return None
    while node is not None:
        if node.value in dict_val:
             dict_val[node.value] = dict_val.get(node.value) + 1
        else:
             dict_val[node.value] = 1
        node = node.next
    res_item = None
    res_count = 0   
    for k, v in dict_val.items():
        if v > res_count:
            res_item = k
            res_count = v                               
    return res_item                             
        
#12.* Добавьте в упорядоченный список возможность найти индекс элемента (параметр) в списке, которая должна работать за o(log N).        
class Node:
    def __init__(self, v):
        self.value = v
        self.prev = None
        self.next = None

class OrderedList:
    def __init__(self, asc):
        self.head = None
        self.tail = None
        self.__ascending = asc
        self.indexes = []

    def compare(self, v1, v2):
        if v1 < v2:
            return -1
        elif v1 == v2:
            return 0
        elif v1 > v2:     
            return 1

    def add(self, value):
        n = Node(value)
        next_node = self.head
        ind = 0
        if next_node == None:
            self.head = n
            self.tail = n
            self.indexes.insert(0, n)
            return
        while next_node != None:
            if self.compare(value, next_node.value) == -1 and self.__ascending == True or self.compare(value, next_node.value) == 0 or self.compare(value, next_node.value) == 1 and self.__ascending == False:
                if next_node.prev == None:
                    next_node.prev = n
                    n.next = next_node
                    self.head = n
                    self.indexes.insert(ind, n)
                    return
                else:                                    
                    tmp_node = next_node.prev
                    tmp_node.next = n
                    n.next = next_node
                    next_node.prev = n
                    n.prev = tmp_node
                    self.indexes.insert(ind, n)
                    return
            elif self.compare(value, next_node.value) == 1 and self.__ascending == True or self.compare(value, next_node.value) == -1 and self.__ascending == False:
                if next_node.next == None:
                    next_node.next = n
                    n.prev = next_node
                    self.tail = n
                    self.indexes.append(n)
                    return
            ind += 1    
            next_node = next_node.next

    def find_index(self, val):
        first = 0
        last = len(self.indexes) - 1
        while first <= last:
            middle = first + (last - first) // 2
            if self.compare(self.indexes[middle].value, val) == 0:
                return middle
            elif self.compare(self.indexes[middle].value, val) == -1 and self.__ascending == True or self.compare(self.indexes[middle].value, val) == 1 and self.__ascending == False:
                first = middle + 1
            else:
                last = middle - 1
        return None

    def find(self, val):
        node = self.head   
        while node is not None:
            if self.compare(node.value, val) == 0:
                return node
            if self.compare(node.value, val) == 1 and self.__ascending == True or self.compare(node.value, val) == -1 and self.__ascending == False:
                return None
            node = node.next
        return None

    def delete(self, val):
        node = self.head
        ind = 0
        while node is not None:
            if self.compare(node.value, val) == 0:
                if node.prev == None:
                    if node.next == None:
                        self.tail = None
                    else:
                        node.next.prev = None    
                    self.head = node.next
                    self.indexes.pop(ind)                    
                    node = node.next
                    return
                elif node.next == None:    
                    node.prev.next = None
                    self.tail = node.prev
                    tmp = node
                    node = node.next
                    self.indexes.pop(ind)
                    tmp.prev = None
                    tmp.next = None
                    return
                else:
                    tmp = node
                    node.prev.next = node.next
                    node.next.prev = node.prev
                    node = node.next
                    self.indexes.pop(ind)
                    tmp.prev = None
                    tmp.next = None
                    return
            else:       
                ind += 1       
                node = node.next            
        return None

    def clean(self, asc):
        self.__ascending = asc
        self.head = None
        self.tail = None
        self.indexes = []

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
    
# рефлексия

# 3. Вращение очереди по кругу на N элементов.
# В моем решении использовался промежутоный массив, который можно было не использовать, также можно было бы убрать проверку размера массива

# 4. Очередь с помощью двух стеков.
# Мое решение более медленное т.к. перекладываю из одного стека в другой дважды

# 5. Обращение всех элементов в очереди в обратном порядке.
# В общем решено верно

# 6. Циклическая буферную очередь на базе статического массива фиксированного размера.
# Начальная реализация в моем варианте верная
# Добавление элемента - в общем решено верно
# Удаление элемента - в общем решено верно
# но для обоих методов не реализована преовка head == tail


