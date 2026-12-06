import unittest
from queue import Queue

class QueueTests(unittest.TestCase):

#size() (количество элементов в очереди), enqueue(item)    
    def QueueToList(self, myQueue):
        res = []
        for i in range(myQueue.size()):
            tmp = myQueue.dequeue()
            res.append(tmp)
        for j in range(len(res)):
            myQueue.enqueue(j)    
        return res
    
    #1.1 test dequeue
    def test_queue_dequeue(self):
        q1 = Queue()
        q1.enqueue(1)
        q1.enqueue(2)
        q1.enqueue(3)
        q1.enqueue(4)
        q1.enqueue(5)
        q1.dequeue()
        self.assertEqual(self.QueueToList(q1), [2, 3, 4, 5])
        
    #1.2 test several enqueue and dequeue
    def test_queue_dequeue_enqueue(self):
        q1 = Queue()
        q1.enqueue(1)
        q1.enqueue(2)
        q1.dequeue()
        q1.enqueue(3)
        q1.dequeue()
        q1.enqueue(4)
        q1.enqueue(5)
        q1.dequeue()
        q1.dequeue()
        self.assertEqual(self.QueueToList(q1), [5])    
                
    #1.3 test enqueue
    def test_queue_enqueue(self):
        q1 = Queue()
        q1.enqueue(1)
        q1.enqueue(2)
        q1.enqueue(3)
        q1.enqueue(4)
        q1.enqueue(5)
        self.assertEqual(self.QueueToList(q1), [1, 2, 3, 4, 5])    
        
    #1.4 size queue
    def test_queue_size(self):
        q1 = Queue()
        q1.enqueue(1)
        q1.enqueue(2)
        q1.enqueue(3)
        q1.enqueue(4)
        q1.enqueue(5)
        self.assertEqual(q1.size(), 5)   
                
    #1.5 test dequeue
    def test_dequeue_empty(self):
        q1 = Queue()
        self.assertEqual(q1.dequeue(), None)
        
    #1.6 size empty
    def test_queue_size_empty(self):
        q1 = Queue()
        self.assertEqual(q1.size(), 0)    
             
    
if __name__ == '__main__':
    unittest.main()