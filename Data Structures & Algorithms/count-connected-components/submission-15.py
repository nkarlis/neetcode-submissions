class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for i in range(n)]
        visit = [False] * n
        for v1, v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        def dfs(node):
            visit[node] = True
            for nei in adj[node]:
                if visit[nei] == False:
                    dfs(nei)
        count = 0
        for node in range(n):
            if visit[node] == False:
                dfs(node)
                count += 1
        return count


        
