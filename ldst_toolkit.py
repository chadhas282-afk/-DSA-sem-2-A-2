import ctypes
class DynamicArray:
    
    def __init__(self, initial_capacity=2):
        self._n = 0                                
        self._capacity = initial_capacity
        self._A = self._make_array(self._capacity) 
    def append(self, x):
        if self._n == self._capacity:
            print(f"  [Resize] Capacity {self._capacity} full. Doubling to {2 * self._capacity}...")
            self._resize(2 * self._capacity)
        self._A[self._n] = x
        self._n += 1
    def pop(self):
        if self._n == 0:
            raise IndexError("Pop from empty array")
        self._n -= 1
        element = self._A[self._n]
        self._A[self._n] = None 
        return element
    def _resize(self, c):
        B = self._make_array(c)
        for k in range(self._n): 
            B[k] = self._A[k]
        self._A = B
        self._capacity = c
    def _make_array(self, c):
        return (c * ctypes.py_object)()

    def __str__(self):
        elements = [str(self._A[i]) for i in range(self._n)]
        return f"[{', '.join(elements)}] (Size: {self._n}, Capacity: {self._capacity})"


class _SNode:
    def __init__(self, element, next_node=None):
        self.element = element
        self.next = next_node

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def insert_at_beginning(self, x):
        self.head = _SNode(x, self.head)
        self.size += 1

    def insert_at_end(self, x):
        new_node = _SNode(x)
        if not self.head:
            self.head = new_node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node
        self.size += 1

    def delete_by_value(self, x):
        if not self.head: return
        if self.head.element == x:
            self.head = self.head.next
            self.size -= 1
            return
        curr = self.head
        while curr.next and curr.next.element != x:
            curr = curr.next
        if curr.next:
            curr.next = curr.next.next
            self.size -= 1

    def remove_first(self):
        if not self.head: return None
        val = self.head.element
        self.head = self.head.next
        self.size -= 1
        return val

    def traverse(self): # [cite: 82]
        nodes = []
        curr = self.head
        while curr:
            nodes.append(str(curr.element))
            curr = curr.next
        print(" -> ".join(nodes) if nodes else "Empty List")

class _DNode:
    def __init__(self, element, prev=None, next_node=None):
        self.element = element
        self.prev = prev
        self.next = next_node

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def insert_after(self, target, x): # [cite: 88]
        curr = self.head
        while curr and curr.element != target:
            curr = curr.next
        if curr:
            new_node = _DNode(x, curr, curr.next)
            if curr.next: curr.next.prev = new_node
            curr.next = new_node
            self.size += 1

    def delete_at_position(self, pos): # [cite: 89]
        if pos < 0 or pos >= self.size: return None
        curr = self.head
        for _ in range(pos):
            curr = curr.next
        if curr.prev: curr.prev.next = curr.next
        else: self.head = curr.next
        if curr.next: curr.next.prev = curr.prev
        self.size -= 1
        return curr.element

class Stack:
    def __init__(self):
        self._storage = SinglyLinkedList()

    def push(self, x):
        self._storage.insert_at_beginning(x)

    def pop(self):
        if self.is_empty(): return None
        return self._storage.remove_first()

    def peek(self):
        return self._storage.head.element if self._storage.head else None

    def is_empty(self):
        return self._storage.size == 0

class Queue:
    def __init__(self):
        self._storage = SinglyLinkedList()
        self.tail = None

    def enqueue(self, x):
        new_node = _SNode(x)
        if self.is_empty():
            self._storage.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node
        self._storage.size += 1

    def dequeue(self):
        if self.is_empty(): return None
        val = self._storage.remove_first()
        if self.is_empty(): self.tail = None
        return val

    def is_empty(self):
        return self._storage.size == 0

def is_balanced(expr):
    s = Stack()
    lookup = {')': '(', '}': '{', ']': '['}
    
    if expr == "": return True # [cite: 127]

    for char in expr:
        if char in "({[":
            s.push(char)
        elif char in ")}]":
            if s.is_empty() or s.pop() != lookup[char]:
                return False
    return s.is_empty()


if __name__ == "__main__":
    print("--- TASK 1: Dynamic Array ---")
    da = DynamicArray(2)
    for i in range(1, 12): da.append(i)
    print(f"Full Array: {da}")
    for _ in range(3): da.pop()
    print(f"After 3 pops: {da}")
    print("\n--- TASK 2 & 3: Linked Lists, Stack, Queue ---")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(1); sll.insert_at_beginning(2); sll.insert_at_beginning(3)
    sll.insert_at_end(4); sll.insert_at_end(5); sll.insert_at_end(6)
    sll.delete_by_value(1)
    sll.traverse()
    print("\n--- TASK 4: Parentheses Checker ---")
    test_strings = ["([])", "([)]", "(((", ""]
    for s in test_strings:
        print(f"'{s}' balanced? -> {is_balanced(s)}")