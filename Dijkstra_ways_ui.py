import pygame
import numpy as np
import heapq
import time

from scipy.ndimage import gaussian_filter

# ---------------- CONFIG ----------------
WINDOW_SIZE = 600  # window will be WINDOW_SIZE x WINDOW_SIZE
FPS = 60
COLORS = {
    "background": (30, 30, 30),
    "tile": (200, 200, 200),
    "border": (255, 255, 0),     # frontier
    "visited": (100, 149, 237),  # explored
    "path": (0, 255, 0),         # final path
    "start": (0, 255, 255),
    "end": (255, 0, 0),
}
# ----------------------------------------


class DijkstraVisualizer:
    def __init__(self, grid):
        self.grid = grid
        # normalize grid values between 0 and 1
        self.norm_grid = (self.grid - self.grid.min()) / (self.grid.max() - self.grid.min())

        self.rows, self.cols = grid.shape
        self.tile_size = WINDOW_SIZE // max(self.rows, self.cols)

        pygame.init()
        self.window = pygame.display.set_mode((self.cols * self.tile_size,
                                               self.rows * self.tile_size))
        pygame.display.set_caption("Dijkstra Pathfinding")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", self.tile_size // 3)

    def draw_grid(self, visited, frontier, path, start, end):
        self.window.fill(COLORS["background"])
        for r in range(self.rows):
            for c in range(self.cols):
                rect = pygame.Rect(c * self.tile_size, r * self.tile_size,
                                   self.tile_size, self.tile_size)
                # base gray depends on cost (darker = lower cost, lighter = higher cost)
                base_intensity = int(50 + 205 * self.norm_grid[r, c])
                base_color = (base_intensity, base_intensity, base_intensity)

                # overlay logic (blend instead of overwrite)
                overlay = None
                if (r, c) in visited:
                    overlay = COLORS["visited"]
                if (r, c) in frontier:
                    overlay = COLORS["border"]
                if (r, c) in path:
                    overlay = COLORS["path"]
                if (r, c) == start:
                    overlay = COLORS["start"]
                if (r, c) == end:
                    overlay = COLORS["end"]

                if overlay:
                    # blend base and overlay (70% overlay, 30% base)
                    color = tuple(int(0.3 * b + 0.7 * o) for b, o in zip(base_color, overlay))
                else:
                    color = base_color



                pygame.draw.rect(self.window, color, rect)
                pygame.draw.rect(self.window, COLORS["background"], rect, 1)

                # draw cost value
                text = self.font.render(str(self.grid[r, c]), True, (0, 0, 0))
                text_rect = text.get_rect(center=rect.center)
                self.window.blit(text, text_rect)

        pygame.display.flip()

    def run_dijkstra(self):
        start = (0, 0)
        end = (self.rows - 1, self.cols - 1)

        start_time = time.time()

        # Priority queue: (cost, node)
        pq = [(self.grid[0, 0], start)]
        heapq.heapify(pq)
        came_from = {start: None}
        cost_so_far = {start: self.grid[0, 0]}

        visited = set()
        path = []

        running = True
        found = False

        while pq and running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            current_cost, current = heapq.heappop(pq)

            if current in visited:
                continue
            visited.add(current)

            if current == end:
                found = True
                break

            neighbors = self.get_neighbors(current)
            for nbr in neighbors:
                new_cost = cost_so_far[current] + self.grid[nbr]
                if nbr not in cost_so_far or new_cost < cost_so_far[nbr]:
                    cost_so_far[nbr] = new_cost
                    heapq.heappush(pq, (new_cost, nbr))
                    came_from[nbr] = current

            frontier = [n for _, n in pq]
            self.draw_grid(visited, frontier, [], start, end)
            self.clock.tick(FPS)

        if found:
            # reconstruct path
            path = []
            node = end
            while node:
                path.append(node)
                node = came_from[node]
            path.reverse()

            self.draw_grid(visited, [], path, start, end)

        end_time = time.time()
        print(f"\nExecution time: {end_time - start_time:.4f} seconds")

        # wait until user closes
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

        pygame.quit()

    def get_neighbors(self, node):
        r, c = node
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        neighbors = []
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                neighbors.append((nr, nc))
        return neighbors
    
def generate_continuous_grid(rows=20, cols=20, scale=10, smooth=2):
    """
    Generate a 2D grid with continuous values (like mountains).
    
    rows, cols : dimensions of the grid
    scale      : controls the range of values
    smooth     : higher = smoother transitions (Gaussian blur sigma)
    """
    # random noise
    grid = np.random.rand(rows, cols) * scale

    # smooth with Gaussian filter to create continuity
    grid = gaussian_filter(grid, sigma=smooth)

    # normalize back to integers between 1 and 9
    grid = 1 + (8 * (grid - grid.min()) / (grid.max() - grid.min())).astype(int)
    return grid


if __name__ == "__main__":
    # Example: random grid with values between 1 and 9
    ##grid = np.random.randint(1, 10, (20, 20))
    grid = generate_continuous_grid(30, 30, 20, 2)
    visualizer = DijkstraVisualizer(grid)
    visualizer.run_dijkstra()

## 5021 deslizó por temas de terreno
