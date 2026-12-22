class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj=[[] for i in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visit=[False]*n
        def bfs(node):
            q=deque()
            q.append(node)
            while q:
                ele=q.popleft()
                visit[ele]=True
                for i in adj[ele]:
                    if not visit[i]:
                        q.append(i)
        res=0
        for i in range(n):
            if not visit[i]:
                visit[i]=True
                bfs(i)
                res+=1
        return res




        