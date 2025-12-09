import heapq 

GRAPH_EDGES = [ # Вхідний граф у вигляді списку ребер (u, v, вага)
    (1, 2, 11),
    (1, 3, 7),
    (1, 4, 8),
    (2, 3, 4),
    (2, 5, 3),
    (3, 4, 5),
    (3, 6, 8),
    (4, 6, 7),
    (4, 7, 4),
    (5, 6, 2),
    (5, 8, 11),
    (6, 9, 9),
    (7, 9, 5),
    (7, 10, 11),
    (8, 9, 9),
    (9, 10, 9)
]

def create_adj_list(edges): # Створення списку суміжності
    adj = {}
    for u, v, weight in edges:
        adj.setdefault(u, []).append((v, weight))
        adj.setdefault(v, []).append((u, weight)) 
    return adj

def prim(edges): # Алгоритм Прима
    print("АЛГОРИТМ ПРИМА")
    if not edges:
        print("Граф порожній.")
        return

    adj = create_adj_list(edges)
    all_nodes = list(adj.keys())
    
    start_node = all_nodes[0]
    
    visited = {start_node}
    
    min_heap = []
    for neighbor, weight in adj.get(start_node, []):
        heapq.heappush(min_heap, (weight, start_node, neighbor))
        
    mst_edges = []
    total_weight = 0

    while min_heap and len(visited) < len(adj):
        weight, u, v = heapq.heappop(min_heap)
        
        if v in visited:
            continue
            
        visited.add(v)
        mst_edges.append((u, v, weight))
        total_weight += weight
        
        print(f"Обрано ребро: {u} - {v}, Вага: {weight}")
        
        for neighbor, edge_weight in adj.get(v, []):
            if neighbor not in visited:
                heapq.heappush(min_heap, (edge_weight, v, neighbor))

    print(f"\nЗагальна вага ребер МОД (Прима): {total_weight}")

class UnionFind: # Структура даних "З'єднання-Знаходження"
    def __init__(self, nodes):
        self.parent = {node: node for node in nodes}

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i != root_j:
            self.parent[root_i] = root_j
            return True 
        return False 

def kruskal(edges): # Алгоритм Крускала

    print("\nАЛГОРИТМ КРУСКАЛА")
    if not edges:
        print("Граф порожній.")
        return
        
    sorted_edges = sorted(edges, key=lambda x: x[2]) # Сортування ребер за вагою
    
    nodes = set() # Збір унікальних вузлів
    for u, v, _ in edges:
        nodes.add(u)
        nodes.add(v)
    
    uf = UnionFind(nodes)
    
    mst_edges = []
    total_weight = 0
    
    num_nodes = len(nodes)
    
    for u, v, weight in sorted_edges: # Прохід по відсортованих ребрах
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst_edges.append((u, v, weight))
            total_weight += weight
            
            print(f"Обрано ребро: {u} - {v}, Вага: {weight}")
            
            if len(mst_edges) == num_nodes - 1:
                break
                
    print(f"\nЗагальна вага ребер МОД (Крускал): {total_weight}")

def main():
    print("Вихідний Граф (Ребра та Ваги)")

    total_graph_weight = 0

    for u, v, w in GRAPH_EDGES:
        print(f"Ребро: {u} - {v}, Вага: {w}")
        total_graph_weight += w 

    print(f"\nЗагальна вага всіх ребер у графі: {total_graph_weight}\n")

    prim(GRAPH_EDGES)
    kruskal(GRAPH_EDGES)

if __name__ == "__main__":
    main()
