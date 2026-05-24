import uuid
import networkx as nx
import matplotlib.pyplot as plt


class HeapNode:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


class BinaryHeap:
    def __init__(self):
        self.heap = []

    def insert(self, key):
        self.heap.append(key)
        i = len(self.heap) - 1
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[i] < self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def extract_min(self):
        if not self.heap:
            return None
        min_val = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        i = 0
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
                smallest = right
            if smallest == i:
                break
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest
        return min_val

    def build_tree(self):
        if not self.heap:
            return None
        colors = ["#90EE90", "#66BB6A", "#4DB8A8", "#42A5F5", "#1E88E5", "#1565C0", "#0D47A1", "#1A237E"]
        nodes = {}
        for i, val in enumerate(self.heap):
            depth = (i + 1).bit_length() - 1
            nodes[i] = HeapNode(val, colors[min(depth, len(colors) - 1)])
        for i in range(len(self.heap)):
            left, right = 2 * i + 1, 2 * i + 2
            if left < len(self.heap):
                nodes[i].left = nodes[left]
            if right < len(self.heap):
                nodes[i].right = nodes[right]
        return nodes[0]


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


def draw_heap(heap):
    root = heap.build_tree()
    if not root:
        print("Купа порожня")
        return

    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    colors = [n[1]['color'] for n in tree.nodes(data=True)]
    labels = {n[0]: n[1]['label'] for n in tree.nodes(data=True)}

    plt.figure(figsize=(12, 7))
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=1500, node_color=colors, font_size=10, font_weight='bold')
    plt.title(f"Мін-купа: {heap.heap}")
    plt.show()


if __name__ == "__main__":
    heap = BinaryHeap()
    for val in [15, 10, 20, 8, 2, 25, 5, 12]:
        heap.insert(val)

    print(f"Масив купи: {heap.heap}")
    draw_heap(heap)
