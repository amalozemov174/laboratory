import unittest
from orderedList import OrderedList
from orderedList import Node
#7. Добавьте тесты для добавления, удаления и поиска элемента по его значению -- каждый случай с учётом признака упорядоченности.
class OrderedListTests(unittest.TestCase):
    
    def nodesOrderedListToValues(self, orderedList):
        tmp = orderedList.get_all()
        res = []
        for n in range(len(tmp)):     
            res.append(tmp[n].value)
        return res

#1 add to asc = True orderedList         
    def test_add_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(self.nodesOrderedListToValues(ol), [1, 2, 3, 4, 5])
        self.assertEqual(ol.head.value, 1)
        self.assertEqual(ol.tail.value, 5)
        
#2 add to asc = False orderedList         
    def test_add_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(self.nodesOrderedListToValues(ol), [5, 4, 3, 2, 1])
        self.assertEqual(ol.head.value, 5)
        self.assertEqual(ol.tail.value, 1)
        
#3 delete first element with asc = True orderedList         
    def test_delete_first_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(1)
        self.assertEqual(self.nodesOrderedListToValues(ol), [2, 3, 4, 5])
        self.assertEqual(ol.head.value, 2)
        self.assertEqual(ol.tail.value, 5)
        
#4 delete middle element with asc = True orderedList         
    def test_delete_middle_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(3)
        self.assertEqual(self.nodesOrderedListToValues(ol), [1, 2, 4, 5]) 
        self.assertEqual(ol.head.value, 1)
        self.assertEqual(ol.tail.value, 5)
        
#5 delete last element with asc = True orderedList         
    def test_delete_last_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(5)
        self.assertEqual(self.nodesOrderedListToValues(ol), [1, 2, 3, 4])
        self.assertEqual(ol.head.value, 1)
        self.assertEqual(ol.tail.value, 4)
        
#6 delete first element with asc = False orderedList         
    def test_delete_first_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(1)
        self.assertEqual(self.nodesOrderedListToValues(ol), [5, 4, 3, 2])
        self.assertEqual(ol.head.value, 5)
        self.assertEqual(ol.tail.value, 2)
        
#7 delete middle element with asc = False orderedList         
    def test_delete_middle_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(3)
        self.assertEqual(self.nodesOrderedListToValues(ol), [5, 4, 2, 1]) 
        self.assertEqual(ol.head.value, 5)
        self.assertEqual(ol.tail.value, 1)
        
#8 delete last element with asc = False orderedList         
    def test_delete_last_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(5)
        self.assertEqual(self.nodesOrderedListToValues(ol), [4, 3, 2, 1])
        self.assertEqual(ol.head.value, 4)
        self.assertEqual(ol.tail.value, 1)

#9 delete not exist element with asc = False orderedList         
    def test_delete_not_exist_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(6)
        self.assertEqual(self.nodesOrderedListToValues(ol), [5, 4, 3, 2, 1])
        self.assertEqual(ol.head.value, 5)
        self.assertEqual(ol.tail.value, 1)
   
#10 delete not exist element with asc = True orderedList         
    def test_delete_not_exist_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        ol.delete(6)
        self.assertEqual(self.nodesOrderedListToValues(ol), [1, 2, 3, 4, 5]) 
        self.assertEqual(ol.head.value, 1)
        self.assertEqual(ol.tail.value, 5)
        
#11 delete from empty list asc = True orderedList         
    def test_delete_empty_asc_true(self):
        ol = OrderedList(True)
        ol.delete(6)
        self.assertEqual(self.nodesOrderedListToValues(ol), [])
        self.assertEqual(ol.head, None)
        self.assertEqual(ol.tail, None)
 
#12 delete from empty list asc = False orderedList         
    def test_delete_empty_asc_false(self):
        ol = OrderedList(False)
        ol.delete(6)
        self.assertEqual(self.nodesOrderedListToValues(ol), [])
        self.assertEqual(ol.head, None)
        self.assertEqual(ol.tail, None)
        
#13 find first element with asc = True orderedList         
    def test_find_first_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(1).value, 1)
        
#14 find middle element with asc = True orderedList         
    def test_find_middle_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(3).value, 3) 
        
#15 find last element with asc = True orderedList         
    def test_find_last_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(5).value, 5)
        
#16 find not exist element with asc = True orderedList         
    def test_find_not_exist_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(6), None)  
        
#17 find not in empty list with asc = True orderedList         
    def test_find_empty_asc_true(self):
        ol = OrderedList(True)
        self.assertEqual(ol.find(6), None)
        
#18 find first element with asc = False orderedList         
    def test_find_first_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(1).value, 1)
        
#19 find middle element with asc = False orderedList         
    def test_find_middle_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(3).value, 3) 
        
#20 find last element with asc = False orderedList         
    def test_find_last_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(5).value, 5)
        
#21 find not exist element with asc = False orderedList         
    def test_find_not_exist_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.add(3)
        ol.add(4)
        ol.add(5)
        self.assertEqual(ol.find(6), None)  
        
#22 find not in empty list with asc = False orderedList         
    def test_find_empty_asc_false(self):
        ol = OrderedList(False)
        self.assertEqual(ol.find(6), None)                                   
        
#23 add one element asc = True orderedList         
    def test_add_one_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        self.assertEqual(self.nodesOrderedListToValues(ol), [1])
        self.assertEqual(ol.head.value, 1)
        self.assertEqual(ol.tail.value, 1)
        
#24 add one element asc = True orderedList         
    def test_add_one_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        self.assertEqual(self.nodesOrderedListToValues(ol), [1])
        self.assertEqual(ol.head.value, 1)
        self.assertEqual(ol.tail.value, 1)        

#25 add/delet elements asc = True orderedList         
    def test_add_several_times_asc_true(self):
        ol = OrderedList(True)
        ol.add(1)
        ol.add(2)
        ol.delete(1)
        ol.add(3)
        ol.add(4)
        ol.delete(3)
        ol.delete(3)
        self.assertEqual(self.nodesOrderedListToValues(ol), [2, 4])
        self.assertEqual(ol.head.value, 2)
        self.assertEqual(ol.tail.value, 4)
        
#26 add/delet elements asc = False orderedList         
    def test_add_several_times_asc_false(self):
        ol = OrderedList(False)
        ol.add(1)
        ol.add(2)
        ol.delete(1)
        ol.add(3)
        ol.add(4)
        ol.delete(3)
        ol.delete(3)
        self.assertEqual(self.nodesOrderedListToValues(ol), [4, 2])
        self.assertEqual(ol.head.value, 4)
        self.assertEqual(ol.tail.value, 2)
                                             
if __name__ == '__main__':
    unittest.main()