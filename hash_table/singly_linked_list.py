from typing import Generic, Optional, TypeVar

KT = TypeVar('KT')
VT = TypeVar('VT')


class SinglyLinkedList(Generic[KT, VT]):
    """
    Узел односвязного списка. Содержит пару ключ-значение и ссылку на следующий узел
    Атрибуты:
        key: Ключ
        value: Значение
        next_node: Ссылка на следующий узел в цепочке
    """
    def __init__(
        self,
        key: KT,
        value: VT,
        next_node: Optional['SinglyLinkedList[KT, VT]'] = None
        ) -> None:
        """Инициализация узла"""
        self.key = key
        self.value = value
        self.next_node = next_node