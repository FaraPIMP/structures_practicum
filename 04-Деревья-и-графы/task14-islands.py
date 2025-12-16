from collections import deque


def count_islands_dfs(grid):
    if not grid or not grid[0]:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    island_count = 0
    island_areas = []
    
    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            visited[r][c] or grid[r][c] == 0):
            return 0
        
        visited[r][c] = True
        area = 1
        
        area += dfs(r + 1, c)
        area += dfs(r - 1, c)
        area += dfs(r, c + 1)
        area += dfs(r, c - 1)
        
        return area
    
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1 and not visited[i][j]:
                area = dfs(i, j)
                island_count += 1
                island_areas.append(area)
    
    return island_count, island_areas


def count_islands_bfs(grid):
    if not grid or not grid[0]:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    island_count = 0
    island_areas = []
    
    def bfs(start_r, start_c):
        queue = deque([(start_r, start_c)])
        visited[start_r][start_c] = True
        area = 0
        
        while queue:
            r, c = queue.popleft()
            area += 1
            
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if (0 <= nr < rows and 0 <= nc < cols and 
                    not visited[nr][nc] and grid[nr][nc] == 1):
                    visited[nr][nc] = True
                    queue.append((nr, nc))
        
        return area
    
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1 and not visited[i][j]:
                area = bfs(i, j)
                island_count += 1
                island_areas.append(area)
    
    return island_count, island_areas


def count_islands_8_directions(grid):
    if not grid or not grid[0]:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    island_count = 0
    island_areas = []
    
    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            visited[r][c] or grid[r][c] == 0):
            return 0
        
        visited[r][c] = True
        area = 1
        
        directions = [
            (1, 0), (-1, 0), (0, 1), (0, -1),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]
        
        for dr, dc in directions:
            area += dfs(r + dr, c + dc)
        
        return area
    
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1 and not visited[i][j]:
                area = dfs(i, j)
                island_count += 1
                island_areas.append(area)
    
    return island_count, island_areas


def visualize_grid(grid, title="Сетка"):
    print(f"\n{title}:")
    for row in grid:
        print("  " + " ".join(str(cell) for cell in row))


if __name__ == "__main__":
    grid1 = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1]
    ]
    
    visualize_grid(grid1, "Тестовая сетка 1")
    
    count_dfs, areas_dfs = count_islands_dfs(grid1)
    print(f"\nИспользуя DFS (4 направления):")
    print(f"  Количество островов: {count_dfs}")
    print(f"  Площади островов: {areas_dfs}")
    print(f"  Наибольший остров: {max(areas_dfs) if areas_dfs else 0}")
    
    grid1_copy = [row[:] for row in grid1]
    count_bfs, areas_bfs = count_islands_bfs(grid1_copy)
    print(f"\nИспользуя BFS (4 направления):")
    print(f"  Количество островов: {count_bfs}")
    print(f"  Площади островов: {areas_bfs}")
    
    grid1_copy = [row[:] for row in grid1]
    count_8dir, areas_8dir = count_islands_8_directions(grid1_copy)
    print(f"\nИспользуя DFS (8 направлений - с диагоналями):")
    print(f"  Количество островов: {count_8dir}")
    print(f"  Площади островов: {areas_8dir}"))
    
    print("\n" + "="*60)
    
    grid2 = [
        [1, 1, 1, 1, 0],
        [1, 1, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]
    
    visualize_grid(grid2, "Тестовая сетка 2")
    
    count, areas = count_islands_dfs(grid2)
    print(f"\nКоличество островов: {count}")
    print(f"Площади островов: {areas}")
    
    print("\n" + "="*60)
    
    grid3 = [
        [1, 0, 1, 0, 1],
        [0, 1, 0, 1, 0],
        [1, 0, 1, 0, 1],
        [0, 1, 0, 1, 0]
    ]
    
    visualize_grid(grid3, "Тестовая сетка 3 (Шахматная)")
    
    count_4, areas_4 = count_islands_dfs(grid3)
    print(f"\nС 4 направлениями:")
    print(f"  Количество островов: {count_4}")
    
    grid3_copy = [row[:] for row in grid3]
    count_8, areas_8 = count_islands_8_directions(grid3_copy)
    print(f"\nС 8 направлениями:")
    print(f"  Количество островов: {count_8}")
