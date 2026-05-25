# Завдання 1. Структури даних. Сортування. Робота з однозв'язним списком

# Необхідно написати функцію, яка реалізує реверсування однозв'язного списку, 
# змінюючи посилання між вузлами; розробити алгоритм сортування для однозв'язного списку,
# (вставками/злиттям); написати функцію, що об'єднує два відсортовані однозв'язні списки 
# в один відсортований список.

class Node:
    # Вузол однозв'язного списку
    def __init__(self, value):
        self.value = value
        self.next = None
class LinkedList:
    # Однозв'язний список
    def __init__(self):
        self.head = None
    def append(self, value):
        # Додавання елементу у кінець списку
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def to_list(self):
        # Повернення списку значень вузлів
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return result
    # 1. Реверсування однозв'язного списку
    def reverse(self):
        # Реверсування списку шляхом перенаправлення посилань між вузлами
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
    # 2. Сортування методом злиття
    def sort(self):
        # Сортування списку методом злиття
        self.head = self._merge_sort(self.head)
    def _merge_sort(self, head):
        # Рекурсивна реалізація merge sort для однозв'язного списку
        if not head or not head.next:
            return head
        middle = self._get_middle(head)
        right_head = middle.next
        middle.next = None
        left_sorted = self._merge_sort(head)
        right_sorted = self._merge_sort(right_head)
        return self._merge_two_sorted(left_sorted, right_sorted)
    def _get_middle(self, head):
        # Повернення середнього вузла списку (slow/fast pointers)
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow
    def _merge_two_sorted(self, l1, l2):
        # Об'єднання двох відсортованих списків в один
        dummy = Node(0)
        tail = dummy
        while l1 and l2:
            if l1.value < l2.value:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        tail.next = l1 if l1 else l2
        return dummy.next

# Функція об'єднання двох списків
def merge_two_sorted_lists(list1: LinkedList, list2: LinkedList) -> LinkedList:
    # Повернення нового списку - результату злиття двох відсортованих списків
    result = LinkedList()
    result.head = result._merge_two_sorted(list1.head, list2.head)
    return result

# Функція візуалізації
def visualize_list(head):
    # Виведення списку у вигляді послідовності вузлів
    if head is None:
        print("None")
        return
    parts = []
    current = head
    while current:
        parts.append(f"[ {current.value} ]")
        current = current.next
    print(" → ".join(parts) + " → None")
def print_reverse_steps(head):
    # Демонстрація покрокового реверсування списку
    print("\n=== Реверсування списку ===")
    prev = None
    current = head
    step = 1
    while current:
        print(f"\nКрок {step}:")
        print("prev:    ", end=""); visualize_list(prev)
        print("current: ", end=""); visualize_list(current)
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
        step += 1
    print("\nРезультат реверсування:")
    visualize_list(prev)
    return prev
def print_merge_steps(left, right):
    # Демонстрація покрокового злиття двох відсортованих списків
    print("\n=== Злиття двох списків ===")
    print("Лівий:  ", end=""); visualize_list(left)
    print("Правий: ", end=""); visualize_list(right)
    dummy = Node(0)
    tail = dummy
    step = 1
    while left and right:
        print(f"\nКрок {step}: порівняння {left.value} і {right.value}")
        if left.value < right.value:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next
        step += 1
    tail.next = left if left else right
    print("\nРезультат злиття:")
    visualize_list(dummy.next)
    return dummy.next
# Демонстрація роботи
if __name__ == "__main__":
    lst = LinkedList()
    for x in [5, 1, 4, 2, 3]:
        lst.append(x)
    print("Початковий список:")
    visualize_list(lst.head)
    lst.head = print_reverse_steps(lst.head)
    lst.sort()
    print("\nПісля сортування:")
    visualize_list(lst.head)
    a = LinkedList()
    b = LinkedList()
    for x in [1, 3, 5]:
        a.append(x)
    for x in [2, 4, 6]:
        b.append(x)
    print_merge_steps(a.head, b.head)
