import unittest
from hashTable import HashTable

class HashTableTests(unittest.TestCase):
        
    #1.1 make hash for element
    def test_hash(self):
        h = HashTable(5, 3) 
        self.assertEqual(h.hash_fun('3'), 1)
    
    #1.2 seek slot for hash empty table
    def test_seek_slot_empty_table(self):
        h = HashTable(5, 3)
        self.assertEqual(h.seek_slot('3'), 1)

    #1.3 seek slot for hash table with stap    
    def test_seek_slot_with_step(self):
        h = HashTable(5, 3)
        h.slots[1] = '1'
        self.assertEqual(h.seek_slot('3'), 4)

    #1.4 seek slot for hash table with full hash table    
    def test_seek_slot_with_full_table(self):
        h = HashTable(5, 3)
        h.slots = ['1', '2', '3', '4', '5']
        self.assertEqual(h.seek_slot('3'), None)
 
    #1.5 put to empty table    
    def test_put_empty_slot(self):
        h = HashTable(5, 3)
        index = h.put('3')
        self.assertEqual(index, 1)
        self.assertEqual(h.slots[1], '3')

    #1.6 put with collision
    def test_put_with_collision(self):
        h = HashTable(5, 3)
        self.assertEqual(h.put('3'), 1)
        self.assertEqual(h.put('8'), 4)
        self.assertEqual(h.slots, [None, '3', None, None, '8'])

    #1.7 put with collision
    def test_put_full_table(self):
        h = HashTable(3, 1)
        h.put('a')
        h.put('b')
        h.put('c')
        self.assertEqual(h.put('d'), None)    

    #1.8 find element
    def test_find_(self):
        h = HashTable(5, 3)
        h.put('3')
        self.assertEqual(h.find('3'), 1)

    #1.9 find not exist element
    def test_find_(self):
        h = HashTable(5, 3)
        h.put('3')
        self.assertEqual(h.find('7'), None)

if __name__ == '__main__':
    unittest.main()
