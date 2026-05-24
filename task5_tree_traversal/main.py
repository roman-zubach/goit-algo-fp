import uuid
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class TreeNode:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.color = "#000000"
        self.id = str(uuid.uuid4())


def insert(node, val):
    if node is None:
        return TreeNode(val)
    if val < node.val:
        node.left = insert(node.left, val)
    else:
        node.right = insert(node.right, val)
    return node


def dfs(root):
    if not root:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result


def bfs(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def get_color(order, total):
    t = (order - 1) / max(total - 1, 1)
    r = int(20 + t * 200)
    g = int(50 + t * 180)
    b = int(180 + t * 75)
    return f"#{r:02x}{g:02x}{b:02x}"


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def visualize(root, traversal, title):
    total = len(traversal)
    for i, node in enumerate(traversal):
        node.color = get_color(i + 1, total)

    graph = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(graph, root, pos)

    colors = [n[1]['color'] for n in graph.nodes(data=True)]
    labels = {n[0]: n[1]['label'] for n in graph.nodes(data=True)}
    order = " -> ".join(str(n.val) for n in traversal)

    plt.figure(figsize=(12, 7))
    nx.draw(graph, pos=pos, labels=labels, arrows=False,
            node_size=2000, node_color=colors, font_size=11, font_weight='bold')
    plt.title(f"{title}\n{order}")
    plt.show()


if __name__ == "__main__":
    root = None
    for val in [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 65]:
        root = insert(root, val)

    dfs_order = dfs(root)
    bfs_order = bfs(root)

    print("DFS (стек):", [n.val for n in dfs_order])
    print("BFS (черга):", [n.val for n in bfs_order])

    visualize(root, dfs_order, "DFS — обхід у глибину (стек)")
    visualize(root, bfs_order, "BFS — обхід у ширину (черга)")
