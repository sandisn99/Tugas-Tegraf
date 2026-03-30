from src.graph import (
    create_graph,
    get_degree,
    dfs_traversal,
    bfs_traversal,
    find_shortest_path,
    visualize_graph
)

# 1. Buat graph
edges = [(1, 2), (2, 3), (3, 4), (1, 3)]
G = create_graph(edges)

print("Graph berhasil dibuat:", G.edges())

# 2. Degree
print("Degree node 2:", get_degree(G, 2))

# 3. DFS
print("DFS dari node 1:", dfs_traversal(G, 1))

# 4. BFS
print("BFS dari node 1:", bfs_traversal(G, 1))

# 5. Shortest Path
print("Shortest path dari 1 ke 4:", find_shortest_path(G, 1, 4))

# 6. Visualisasi
visualize_graph(G)
