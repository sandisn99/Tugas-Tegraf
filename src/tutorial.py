from src.graph import (
    create_graph,
    get_degree,
    dfs_traversal,
    bfs_traversal,
    find_shortest_path,
    visualize_graph
)

# 1. Buat graph (lebih kompleks biar menarik)
edges = [
    (1, 2), (1, 3),
    (2, 4), (3, 4),
    (4, 5), (5, 6),
    (3, 6)
]

G = create_graph(edges)

print("=== GRAPH ===")
print("Edges:", list(G.edges()))

# 2. Degree
print("\n=== DEGREE ===")
print("Degree node 2:", get_degree(G, 2))

# 3. DFS
print("\n=== DFS ===")
print("DFS dari node 1:", dfs_traversal(G, 1))

# 4. BFS
print("\n=== BFS ===")
print("BFS dari node 1:", bfs_traversal(G, 1))

# 5. Shortest Path
print("\n=== SHORTEST PATH ===")
print("Shortest path dari 1 ke 6:", find_shortest_path(G, 1, 6))

# 6. Visualisasi
print("\n=== VISUALISASI ===")
visualize_graph(G)
