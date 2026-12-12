import unittest
from deque import Deque
#7.2. Добавьте для каждого из четырёх вышеупомянутых методов тесты: 
# проверяйте изменившуюся длину очереди и наличие или отстутствие 
# в ней добавляемого/удаляемого элемента.
#addHead/removeHead и addTail/removeTail
class DequeTests(unittest.TestCase):
    
    def DequeToList(self, myDeque):
        res = []
        for i in range(myDeque.size()):
            tmp = myDeque.removeTail()
            res.append(tmp)
        for j in range(len(res)):
            myDeque.addTail(res[j])    
        return res
    
    #1.1 test addHead
    def test_deque_addHead(self):
        q1 = Deque()
        q1.addFront(1)
        q1.addFront(2)
        q1.addFront(3)
        q1.addFront(4)
        q1.addFront(5)
        self.assertEqual(self.DequeToList(q1), [1, 2, 3, 4, 5])
        self.assertEqual(q1.size(), 5)
        
    #1.2 test several addFront/removeHead and addTail/removeTail
    def test_deque_add_remove(self):
        q1 = Deque()
        q1.addFront(1)
        q1.removeFront()
        q1.addFront(3)
        q1.addTail(4)
        q1.addTail(5)
        q1.removeTail()
        self.assertEqual(self.DequeToList(q1), [4, 3])    
        self.assertEqual(q1.size(), 2)
                
    #1.3 test removeFront
    def test_deque_removeFront(self):
        q1 = Deque()
        q1.addFront(1)
        q1.addFront(2)
        q1.addFront(3)
        q1.addFront(4)
        q1.addFront(5)
        q1.removeFront()
        self.assertEqual(self.DequeToList(q1), [1, 2, 3, 4])
        self.assertEqual(q1.size(), 4)
        
    # #1.4 addTail
    def test_deque_addTail(self):
        q1 = Deque()
        q1.addTail(1)
        q1.addTail(2)
        q1.addTail(3)
        q1.addTail(4)
        q1.addTail(5)
        self.assertEqual(self.DequeToList(q1), [5, 4, 3, 2, 1])
        self.assertEqual(q1.size(), 5)  
              
    #1.5 removeTail
    def test_deque_removeTail(self):
        q1 = Deque()
        q1.addTail(1)
        q1.addTail(2)
        q1.addTail(3)
        q1.addTail(4)
        q1.addTail(5)
        q1.removeTail()
        self.assertEqual(self.DequeToList(q1), [4, 3, 2, 1])
        self.assertEqual(q1.size(), 4)
                         
    #1.6 empty removeTail
    def test_deque_empty_removeTail(self):
        q1 = Deque()
        self.assertEqual(q1.removeTail(), None)
        
    #1.7 empty removeHead
    def test_deque_empty_removeFront(self):
        q1 = Deque()
        self.assertEqual(q1.removeFront(), None)    
        
if __name__ == '__main__':
    unittest.main()
     