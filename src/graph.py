import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# 1. Create Graph


def create_graph(edges: list[tuple[int, int]]) -> nx.Graph:
    G = nx.Graph()
    G.add_edges_from(edges)
    return G


# 2. Get Degree
def get_degree(G: nx.Graph, node: int) -> int:
    return G.degree[node]


# 3. DFS Traversal
def dfs_traversal(G: nx.Graph, start: int) -> list[int]:
    visited = []
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.append(node)
            # tambahkan tetangga (dibalik biar urutan rapi)
            neighbors = list(G.neighbors(node))
            neighbors.reverse()
            stack.extend(neighbors)

    return visited


# 4. BFS Traversal
def bfs_traversal(G: nx.Graph, start: int) -> list[int]:
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend(G.neighbors(node))

    return visited


# 5. Shortest Path
def find_shortest_path(G: nx.Graph, source: int, target: int) -> list[int]:
    return nx.shortest_path(G, source=source, target=target)


# 6. Visualize Graph
def visualize_graph(G: nx.Graph) -> None:
    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=500)
    plt.savefig("graph.png")
    plt.show()
