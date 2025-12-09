from collections import deque, defaultdict


class GraphAdjacencyMatrix:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.matrix = [[0 for _ in range(num_vertices)] for _ in range(num_vertices)]

    def add_edge(self, u, v, weight=1):
        if 0 <= u < self.num_vertices and 0 <= v < self.num_vertices:
            self.matrix[u][v] = weight

    def add_undirected_edge(self, u, v, weight=1):
        self.add_edge(u, v, weight)
        self.add_edge(v, u, weight)

    def remove_edge(self, u, v):
        if 0 <= u < self.num_vertices and 0 <= v < self.num_vertices:
            self.matrix[u][v] = 0

    def has_edge(self, u, v):
        if 0 <= u < self.num_vertices and 0 <= v < self.num_vertices:
            return self.matrix[u][v] != 0
        return False

    def get_neighbors(self, vertex):
        neighbors = []
        for i in range(self.num_vertices):
            if self.matrix[vertex][i] != 0:
                neighbors.append(i)
        return neighbors

    def print_matrix(self):
        print("Матрица смежности:")
        for row in self.matrix:
            print(row)


class GraphAdjacencyList:
    def __init__(self):
        self.adjacency_list = defaultdict(list)

    def add_edge(self, u, v, weight=1):
        self.adjacency_list[u].append((v, weight))

    def add_undirected_edge(self, u, v, weight=1):
        self.add_edge(u, v, weight)
        self.add_edge(v, u, weight)

    def remove_edge(self, u, v):
        self.adjacency_list[u] = [(vertex, weight) for vertex, weight in self.adjacency_list[u] if vertex != v]

    def has_edge(self, u, v):
        return any(vertex == v for vertex, _ in self.adjacency_list[u])

    def get_neighbors(self, vertex):
        return [v for v, _ in self.adjacency_list[vertex]]

    def print_list(self):
        print("Список смежности:")
        for vertex, neighbors in sorted(self.adjacency_list.items()):
            print(f"{vertex}: {neighbors}")


def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


def dfs(graph, start):
    visited = set()
    result = []

    def dfs_recursive(vertex):
        visited.add(vertex)
        result.append(vertex)

        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                dfs_recursive(neighbor)

    dfs_recursive(start)
    return result


def shortest_path_bfs(graph, start, end):
    if start == end:
        return [start]

    visited = {start}
    queue = deque([(start, [start])])

    while queue:
        vertex, path = queue.popleft()

        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                new_path = path + [neighbor]

                if neighbor == end:
                    return new_path

                visited.add(neighbor)
                queue.append((neighbor, new_path))

    return None


if __name__ == "__main__":
    print("="*60)
    print("ГРАФ С МАТРИЦЕЙ СМЕЖНОСТИ")
    print("="*60)
    
    graph_matrix = GraphAdjacencyMatrix(6)
    
    edges = [
        (0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (3, 5), (4, 5)
    ]
    
    print("\nДобавление рёбер:")
    for u, v in edges:
        graph_matrix.add_undirected_edge(u, v)
        print(f"  {u} <-> {v}")
    
    print()
    graph_matrix.print_matrix()
    
    print("\nОбход BFS начиная с вершины 0:")
    bfs_result = bfs(graph_matrix, 0)
    print(f"  {bfs_result}")
    
    print("\nОбход DFS начиная с вершины 0:")
    dfs_result = dfs(graph_matrix, 0)
    print(f"  {dfs_result}")
    
    print("\nКратчайший путь от 0 до 5:")
    path = shortest_path_bfs(graph_matrix, 0, 5)
    print(f"  {path if path else 'Путь не найден'}")
    
    print("\n" + "="*60)
    print("ГРАФ СО СПИСКОМ СМЕЖНОСТИ")
    print("="*60)
    
    graph_list = GraphAdjacencyList()
    
    print("\nДобавление рёбер:")
    for u, v in edges:
        graph_list.add_undirected_edge(u, v)
        print(f"  {u} <-> {v}")
    
    print()
    graph_list.print_list()
    
    print("\nОбход BFS начиная с вершины 0:")
    bfs_result = bfs(graph_list, 0)
    print(f"  {bfs_result}")
    
    print("\nОбход DFS начиная с вершины 0:")
    dfs_result = dfs(graph_list, 0)
    print(f"  {dfs_result}")
    
    print("\nКратчайший путь от 0 до 5:")
    path = shortest_path_bfs(graph_list, 0, 5)
    print(f"  {path if path else 'Путь не найден'}")
    
    print("\n" + "="*60)
    print("ПРИМЕР ВЗВЕШЕННОГО ГРАФА")
    print("="*60)
    
    weighted_graph = GraphAdjacencyList()
    weighted_edges = [
        (0, 1, 4), (0, 2, 1), (1, 3, 1), (2, 1, 2), (2, 3, 5), (3, 4, 3)
    ]
    
    print("\nДобавление взвешенных рёбер:")
    for u, v, w in weighted_edges:
        weighted_graph.add_edge(u, v, w)
        print(f"  {u} -> {v} (вес: {w})")
    
    print()
    weighted_graph.print_list()
