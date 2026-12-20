class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = [[] for i in range(numCourses)]
        for pre, crs in prerequisites:
            preMap[pre].append(crs)
        visiting = set()
        def dfs(crs):
            if crs in visiting:
                return False
            if preMap[crs] == []:
                return True
            visiting.add(crs)
            for nei in preMap[crs]:
                if not dfs(nei):
                    return False
            preMap[crs] = []
            visiting.remove(crs)
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True