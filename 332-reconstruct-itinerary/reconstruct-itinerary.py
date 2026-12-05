class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        if not tickets or len(tickets) == 0:
            return []
        n = len(tickets)
        
        graph = defaultdict(list)

        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)
        
        print(graph)
        res = []
        
        def dfs(node):
            while graph[node]:
                edge = graph[node].pop()
                dfs(edge)
            res.append(node)
                
        dfs("JFK")
        return res[::-1]

            

        