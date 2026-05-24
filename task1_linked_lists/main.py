from typing import Optional


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) if elements else "Empty list")

    @staticmethod
    def from_list(data_list):
        ll = LinkedList()
        for data in data_list:
            ll.append(data)
        return ll


def reverse_linked_list(head: Optional[Node]) -> Optional[Node]:
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev


def merge_two_sorted_lists(l1: Optional[Node], l2: Optional[Node]) -> Optional[Node]:
    dummy = Node(0)
    current = dummy
    while l1 and l2:
        if l1.data <= l2.data:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next
    current.next = l1 if l1 else l2
    return dummy.next


def merge_sort_linked_list(head: Optional[Node]) -> Optional[Node]:
    if not head or not head.next:
        return head
    prev = None
    slow = head
    fast = head
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    if prev:
        prev.next = None
    left = merge_sort_linked_list(head)
    right = merge_sort_linked_list(slow)
    return merge_two_sorted_lists(left, right)


if __name__ == "__main__":
    print("--- Реверсування ---")
    ll = LinkedList.from_list([1, 2, 3, 4, 5])
    ll.print_list()
    ll.head = reverse_linked_list(ll.head)
    ll.print_list()

    print("\n--- Сортування ---")
    ll2 = LinkedList.from_list([5, 2, 8, 1, 9, 3])
    ll2.print_list()
    ll2.head = merge_sort_linked_list(ll2.head)
    ll2.print_list()

    print("\n--- Злиття двох відсортованих списків ---")
    ll3 = LinkedList.from_list([1, 3, 5, 7])
    ll4 = LinkedList.from_list([2, 4, 6, 8])
    ll3.print_list()
    ll4.print_list()
    merged = LinkedList()
    merged.head = merge_two_sorted_lists(ll3.head, ll4.head)
    merged.print_list()
