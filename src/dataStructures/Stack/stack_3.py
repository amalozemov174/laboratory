import unittest
from stack import Stack

class StackTests(unittest.TestCase):

#size    
    def StackToList(self, myStack):
        res = []
        for i in range(myStack.size()):
            tmp = myStack.pop()
            res.append(tmp)
        return res
    
    #1.1 pop element
    def test_stack_regress(self):
        s1 = Stack()
        s1.push(1)
        s1.push(2)
        s1.push(3)
        s1.push(4)
        s1.push(5)
        res1 = s1.pop()
        self.assertEqual(res1, 5)
        self.assertEqual(self.StackToList(s1), [4, 3, 2, 1])
                   
    #1.2 pop emply stack     
    def test_stack_empty(self):
        s1 = Stack()
        res1 = s1.pop()
        self.assertEqual(res1, None)
        self.assertEqual(self.StackToList(s1), [])
    
    #1.3 peek element
    def test_stack_peek_regress(self):
        s1 = Stack()
        s1.push(1)
        s1.push(2)
        s1.push(3)
        s1.push(4)
        s1.push(5)
        res1 = s1.peek()
        res_arr = []
        for i in range(5):
            res_arr.append(s1.peek())
        self.assertEqual(res1, 5)
        self.assertEqual(self.StackToList(s1), [5, 4, 3, 2, 1])
        self.assertEqual(res_arr, [5, 5, 5, 5, 5])       
                   
    #1.4 pop emply stack     
    def test_stack_peek_empty(self):
        s1 = Stack()
        res1 = s1.peek()
        self.assertEqual(res1, None)
        self.assertEqual(self.StackToList(s1), [])
                   
    #1.5 push element
    def test_stack_push_regress(self):
        s1 = Stack()
        s1.push(1)
        s1.push(2)
        s1.push(3)
        s1.push(4)
        s1.push(5)
        self.assertEqual(self.StackToList(s1), [5, 4, 3, 2, 1])
                   
    #1.6 push None stack     
    def test_stack_push_empty(self):
        s1 = Stack()
        s1.push(None)
        self.assertEqual(self.StackToList(s1), [None])
        
    #1.7 size emply stack     
    def test_stack_size_empty(self):
        s1 = Stack()
        self.assertEqual(s1.size(), 0)
                   
    #1.8 push element
    def test_stack_size_not_empty(self):
        s1 = Stack()
        s1.push(1)
        s1.push(2)
        s1.push(3)
        s1.push(4)
        s1.push(5)
        self.assertEqual(s1.size(), 5)    
                                     
if __name__ == '__main__':
    unittest.main()