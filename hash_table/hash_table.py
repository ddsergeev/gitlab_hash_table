from collections.abc import MutableMapping
from typing import Generator, TypeVar, Union, Optional
from .singly_linked_list import SinglyLinkedList

KT = TypeVar('KT')
VT = TypeVar('VT')

def hash_function(obj: Union[str, int], cap: int) -> int:
    """
    Хеш-функция. Преобразует ключ в индекс бакета хеш-таблицы
    Аргументы:
        obj: Ключ, который необходимо преоразовать
        cap: Количество бакетов хеш-таблицы
    """
    if isinstance(obj, str):
        if len(obj) > 1024:
            raise ValueError("String must be shorter than 1024")
        x = 0
        for i in range(len(obj)):
            x += ord(obj[i]) * (i + 1)
        return x % cap
    elif isinstance(obj, int):
        if obj < 0 or obj > 1000000:
            raise ValueError("Integers must be between 0 and 1000000")
        return obj % cap
    raise TypeError(f"Wrong key type: {type(obj)}, must be str or int")

class HashTable(MutableMapping[KT, VT]):
    """
    Реализация хеш-таблицы с разрешением коллизий через односвязные списки
    Атрибуты:
        capacity: Количество бакетов в хеш-таблице
        buckets: Список бакетов, содержащих односвязные списки
        size: Текущее количество пар ключ-значение в хеш-таблице
    """
    def __init__(self, capacity: int) -> None:
        """Инициализация хеш-таблицы"""
        if capacity <= 0:
            raise ValueError("Capacity must be bigger than 0")
        self.capacity = capacity
        self.buckets: list[Optional["SinglyLinkedList[KT, VT]"]] = [None] * capacity
        self.size = 0

    def __getitem__(self, key: KT, /) -> VT:
        """
        Возвращает значение по ключу
        Аргументы:
            key: Ключ
        """
        bucket_index = hash_function(key, self.capacity)
        cur = self.buckets[bucket_index]

        while cur is not None:
            if cur.key == key:
                return cur.value
            cur = cur.next_node
        
        raise KeyError(f"Wrong key: {key}")

    def __setitem__(self, key: KT, value: VT, /) -> None:
        """
        Устанавливает значение по ключу
        Если ключ уже существует, обновляет его значение
        Если ключа не существует, добавляет новую пару ключ-значение
        Аргументы:
            key: Ключ
            value: Значение
        """
        bucket_index = hash_function(key, self.capacity)
        cur = self.buckets[bucket_index]

        while cur is not None:
            if cur.key == key:
                cur.value = value
                return
            cur = cur.next_node
        
        new_node = SinglyLinkedList(key, value, self.buckets[bucket_index])
        self.buckets[bucket_index] = new_node
        self.size += 1

    def __delitem__(self, key: KT, /) -> None:
        """
        Удаляет пару ключ-значение по ключу
        Аргументы:
            key: ключ
        """
        bucket_index = hash_function(key, self.capacity)
        cur = self.buckets[bucket_index]
        prev = None
        
        while cur is not None:
            if cur.key == key:
                if prev is None:
                    self.buckets[bucket_index] = cur.next_node
                else:
                    prev.next_node = cur.next_node
                
                self.size -= 1
                return
            
            prev = cur
            cur = cur.next_node
        
        raise KeyError(f"Wrong key: {key}")

    def __iter__(self) -> Generator[KT, None, None]:
        """Возвращает генератор по всем ключам хеш-таблицы"""
        for bucket in self.buckets:
            cur = bucket
            while cur is not None:
                yield cur.key
                cur = cur.next_node

    def __len__(self) -> int:
        """Возвращает количество элементов, содержащихся в хеш-таблице"""
        return self.size