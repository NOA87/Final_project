# Завдання 5.

# Використовуючи код завдання 4 для побудови бінарного дерева, 
# створити програму, яка візуалізує обходи дерева: у глибину та в ширину.
# Має відображати кожен крок у вузлах з різними кольорами, 
# використовуючи 16-систему RGB (приклад #1296F0). Кольори вузлів мають змінюватися 
# від темних до світлих відтінків, залежно від послідовності обходу. 
# Кожен вузол при його відвідуванні має отримувати унікальний колір, 
# який візуально відображає порядок обходу. Використовувати стек та чергу, НЕ рекурсію.

import uuid
import networkx as nx
import matplotlib.pyplot as plt

# Клас вузла дерева
class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None            # Лівий нащадок
        self.right = None           # Правий нащадок
        self.val = key              # Значення вузла
        self.color = color          # Колір вузла
        self.id = str(uuid.uuid4()) # Унікальний ID для графа
# Будуємо дерево з масиву (індексна модель)
def build_tree(arr, i=0):
    # Якщо індекс виходить за межі масиву — вузла немає
    if i >= len(arr):
        return None
    # Створюємо вузол
    node = Node(arr[i])
    # Рекурсивно створюємо дітей
    node.left = build_tree(arr, 2*i + 1)
    node.right = build_tree(arr, 2*i + 2)
    return node
# Додаємо вузли та ребра до графа
def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        # Додаємо вузол у граф
        graph.add_node(node.id, color=node.color, label=node.val)

        # Лівий нащадок
        if node.left:
            graph.add_edge(node.id, node.left.id)
            lx = x - 1 / 2**layer
            pos[node.left.id] = (lx, y - 1)
            add_edges(graph, node.left, pos, lx, y - 1, layer + 1)
        # Правий нащадок
        if node.right:
            graph.add_edge(node.id, node.right.id)
            rx = x + 1 / 2**layer
            pos[node.right.id] = (rx, y - 1)
            add_edges(graph, node.right, pos, rx, y - 1, layer + 1)
    return graph
# Малюємо один крок обходу
def draw_step(graph, pos, visited):
    colors = []
    # Формуємо список кольорів: відвідані — темніші
    for node in graph.nodes():
        if node in visited:
            # Робимо колір темнішим залежно від порядку
            idx = visited.index(node)
            colors.append(f"#{50 + idx*20:02x}00c8")
        else:
            colors.append("skyblue")
    # Підписи вузлів
    labels = {node: data["label"] for node, data in graph.nodes(data=True)}

    # Малюємо граф
    nx.draw(graph, pos, labels=labels, node_color=colors, with_labels=True)
    plt.pause(0.8)  # Пауза для анімації
    plt.clf()       # Очищаємо екран перед наступним кроком
# DFS — обхід у глибину
def dfs(root):
    graph = nx.DiGraph()
    pos = {root.id: (0, 0)}
    # Створюємо граф
    add_edges(graph, root, pos)
    stack = [root]   # Стек для DFS
    visited = []     # Список відвіданих вузлів
    plt.figure()
    while stack:
        node = stack.pop()  # Беремо останній елемент

        if node.id not in visited:
            visited.append(node.id)
            draw_step(graph, pos, visited)

            # Спочатку додаємо правого, щоб лівий був першим у обході
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    plt.show()
# BFS — обхід у ширину
def bfs(root):
    graph = nx.DiGraph()
    pos = {root.id: (0, 0)}
    # Створюємо граф
    add_edges(graph, root, pos)
    queue = [root]   # Черга для BFS
    visited = []     # Список відвіданих вузлів
    plt.figure()
    while queue:
        node = queue.pop(0)  # Беремо перший елемент
        if node.id not in visited:
            visited.append(node.id)
            draw_step(graph, pos, visited)
            # Додаємо дітей у чергу
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    plt.show()
# Масив для побудови дерева
tree_array = [10, 7, 5, 3, 2, 1]
# Будуємо дерево
root = build_tree(tree_array)
# Запускаємо DFS
dfs(root)
# Запускаємо BFS
bfs(root)