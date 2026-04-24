import unittest
from hash_table.hash_table import HashTable, hash_function

class HashTableTestCase(unittest.TestCase):
    def test__getitem__setitem__len__(self):
        ht = HashTable(5)
        ht[1] = "value"
        self.assertEqual(ht[1], "value")
        
        ht[1] = "new_value"
        self.assertEqual(ht[1], "new_value")
        self.assertEqual(len(ht), 1)
        
        ht[2] = 123
        self.assertEqual(len(ht), 2)

        ht[3] = 999
        self.assertEqual(len(ht), 3)

    def test___delitem__(self): 
        ht = HashTable(3)
        ht[1] = 11
        del(ht[1])
        with self.assertRaises(KeyError):
            ht[1]
    
    def test_delitem_len(self):
        ht = HashTable(3)
        ht[1] = 11
        ht[2] = 22
        self.assertEqual(len(ht), 2)
        del(ht[2])
        self.assertEqual(len(ht), 1)

    def test___iter__(self):
        ht = HashTable(10)
        data = {1: 11, 2: 22, 3: 33, 4: 44}
        for k, v in data.items():
            ht[k] = v
        res = []
        for i in ht:
            res.append(i)
        self.assertEqual(res, list(data.keys()))
    
    def test___eq__(self): 
        ht1 = HashTable(3)
        ht2 = HashTable(3)
        ht1[1] = 11
        ht2[1] = 11
        self.assertEqual(ht1 == ht2, True)

    def test___contains__(self): 
        ht = HashTable(3)
        ht[1] = 11
        ht[2] = 22
        self.assertTrue(1 in ht)
        self.assertFalse("2" in ht)
        del ht[1]
        self.assertFalse(1 in ht)

    def test___contains___collision(self): 
        ht = HashTable(2)
        ht[1] = 11
        ht[2] = 22
        ht[3] = 33
        self.assertTrue(1 in ht)
        self.assertTrue(2 in ht)
        self.assertTrue(3 in ht)
        self.assertFalse(4 in ht)
        
    def test_keys(self): 
        ht = HashTable(3)
        data = {1: 11, 2: 22, 3: 33}
        for k, v in data.items():
            ht[k] = v
        self.assertEqual(set(ht.keys()), set(data.keys()))

    def test_values(self): 
        ht = HashTable(3)
        data = {1: 11, 2: 22, 3: 33}
        for k, v in data.items():
            ht[k] = v
        self.assertEqual(set(ht.values()), set(data.values()))

    def test_items(self): 
        ht = HashTable(3)
        data = {1: 11, 2: 22, 3: 33}
        for k, v in data.items():
            ht[k] = v
        self.assertEqual(set(ht.items()), set(data.items()))

    def test_update(self): 
        ht1 = HashTable(3)
        ht2 = HashTable(5)
        ht3 = HashTable(10)
        ht1[1] = 11
        ht2[4] = 44
        ht1.update(ht2)
        self.assertEqual(ht1[4], 44)
        ht3[1] = 111
        ht3[4] = 444
        ht3[9] = 999
        ht1.update(ht3)
        self.assertEqual(ht1[1], 111)
        self.assertEqual(ht1[4], 444)
        self.assertEqual(ht1[9], 999)

    def test_setdefault(self): 
        ht = HashTable(10)
        ht.setdefault(1, "default")
        self.assertEqual(ht[1], "default")
        ht.setdefault(1, "new")
        self.assertEqual(ht[1], "default")
        ht.setdefault(2)
        self.assertIsNone(ht[2])

    def test_get(self):
        ht = HashTable(3)
        ht[1] = 11
        self.assertEqual(ht.get(1), 11)
        self.assertIsNone(ht.get("wrong_key"))
        del(ht[1])
        self.assertIsNone(ht.get(1))

    def test_pop(self): 
        ht = HashTable(3)
        ht[1] = 11
        res = ht.pop(1)
        self.assertEqual(res, 11)
        with self.assertRaises(KeyError):
            ht.pop("wrong_key")

    def test_popitem(self): 
        ht = HashTable(3)
        ht[1] = 11
        k, v = ht.popitem()
        self.assertEqual(len(ht), 0)
        self.assertNotIn(k, ht)
        self.assertEqual(k, 1)
        self.assertEqual(v, 11)
        with self.assertRaises(KeyError):
            ht.popitem()

    def test_clear(self): 
        ht = HashTable(3)
        ht[1] = 11
        ht[2] = 22
        ht[3] = 33
        self.assertEqual(len(ht), 3)
        ht.clear()
        self.assertEqual(len(ht), 0)
        self.assertFalse(1 in ht)
        ht[2] = "new_value"
        self.assertEqual(len(ht), 1)
        self.assertEqual(ht[2], "new_value")

    def test_wrong_key(self):
        ht = HashTable(3)
        with self.assertRaises(KeyError):
            ht["wrong_key"]

    def test_empty_list(self):
        ht = HashTable(3)
        self.assertEqual(list(ht), [])
    
    def test_collision(self):
        ht = HashTable(2)
        ht[1] = 11
        ht[2] = 22
        ht[3] = 33
        self.assertEqual(ht[1], 11)
        self.assertEqual(ht[2], 22)
        self.assertEqual(ht[3], 33)

class HashFunctionTestCase(unittest.TestCase):
    def test_hash_function(self): 
        cap = 10
        self.assertEqual(hash_function(0, cap), 0)
        self.assertEqual(hash_function(1, cap), 1)
        self.assertEqual(hash_function(11, cap), 1)

    def test_wrong_key(self):
        cap = 3
        with self.assertRaises(TypeError):
            hash_function(1.234, cap)
        with self.assertRaises(ValueError):
            hash_function(-1, cap)
        with self.assertRaises(ValueError):
            hash_function(999999999, cap)
        with self.assertRaises(ValueError):
            hash_function("a" * 1025, cap)