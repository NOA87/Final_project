# Завдання 4.
# Написати програму, яка будує дерево з масиву бінарної купи
# побудувати функцію, що буде візуалізувати бінарну купу.

import uuid
import networkx as nx
import matplotlib.pyplot as plt

# Клас вузла дерева
class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None            # Лівий нащадок
        self.right = None           # Правий нащадок
        self.val = key              # Значення вузла
        self.color = color          # Колір вузла (для візуалізації)
        self.id = str(uuid.uuid4()) # Унікальний ID для графа

# Функція будує дерево з масиву купи
def build_heap_tree(arr, i=0):
    # Якщо індекс виходить за межі масиву — вузла немає
    if i >= len(arr):
        return None

    # Створюємо вузол з поточним значенням
    node = Node(arr[i])

    # Рекурсивно створюємо лівого та правого дітей
    node.left = build_heap_tree(arr, 2*i + 1)
    node.right = build_heap_tree(arr, 2*i + 2)

    return node

# Додаємо вузли та ребра до графа
def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        # Додаємо вузол у граф
        graph.add_node(node.id, color=node.color, label=node.val)

        # Якщо є лівий нащадок — додаємо ребро
        if node.left:
            graph.add_edge(node.id, node.left.id)

            # Обчислюємо позицію лівого вузла
            lx = x - 1 / 2**layer
            pos[node.left.id] = (lx, y - 1)

            # Рекурсивно додаємо піддерево
            add_edges(graph, node.left, pos, lx, y - 1, layer + 1)

        # Якщо є правий нащадок — додаємо ребро
        if node.right:
            graph.add_edge(node.id, node.right.id)

            # Обчислюємо позицію правого вузла
            rx = x + 1 / 2**layer
            pos[node.right.id] = (rx, y - 1)

            # Рекурсивно додаємо піддерево
            add_edges(graph, node.right, pos, rx, y - 1, layer + 1)

    return graph

# Функція для візуалізації дерева
def draw_tree(root):
    graph = nx.DiGraph()                 # Створюємо орієнтований граф
    pos = {root.id: (0, 0)}              # Початкова позиція кореня

    # Додаємо всі вузли та ребра
    graph = add_edges(graph, root, pos)

    # Отримуємо кольори вузлів
    colors = [data["color"] for _, data in graph.nodes(data=True)]

    # Підписи вузлів (значення)
    labels = {node: data["label"] for node, data in graph.nodes(data=True)}

    # Малюємо граф
    nx.draw(graph, pos, labels=labels, node_color=colors, with_labels=True)
    plt.show()

# Масив, який представляє бінарну купу
heap_array = [10, 7, 5, 3, 2, 1]

# Будуємо дерево
root = build_heap_tree(heap_array)

# Візуалізуємо
draw_tree(root)
