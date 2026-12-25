class CountSquares:

    def __init__(self):
        self.ptsCount = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:
        self.ptsCount[tuple(point)] += 1
        self.pts.append(point)
        

    def count(self, point: List[int]) -> int:
        px, py = point
        result = 0
        for x, y in self.pts:
            if (abs(px - x) != abs(py- y) or px == x or py == y):
                continue
            result += self.ptsCount[(px, y)] * self.ptsCount[(x, py)]
        return result
        
