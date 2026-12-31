class CountSquares:

    def __init__(self):
        self.countPts = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:
        self.countPts[tuple(point)] += 1
        self.pts.append(point)
        

    def count(self, point: List[int]) -> int:
        px, py = point
        res = 0
        for x, y in self.pts:
            if( abs(px - x) != abs(py - y) or px == x or py == y):
                continue
            res +=  self.countPts[(px, y)] *  self.countPts[(x, py)]
        return res
        
