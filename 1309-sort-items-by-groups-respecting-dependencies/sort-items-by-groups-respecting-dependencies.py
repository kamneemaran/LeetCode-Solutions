from collections import deque, defaultdict

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        group = group[:]
        group_count = m

        for i in range(n):
            if group[i] == -1:
                group[i] = group_count
                group_count += 1

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(group_count)]

        item_indegree = [0] * n
        group_indegree = [0] * group_count

        for item in range(n):
            for prerequisite in beforeItems[item]:
                item_graph[prerequisite].append(item)
                item_indegree[item] += 1

                group_before = group[prerequisite]
                group_current = group[item]

                if group_before != group_current:
                    group_graph[group_before].append(group_current)
                    group_indegree[group_current] += 1

        def topological_sort(graph, indegree):

            queue = deque()
            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(order) != len(indegree):
                return []

            return order

        group_order = topological_sort(
            group_graph,
            group_indegree
        )

        if not group_order:
            return []

        item_order = topological_sort(
            item_graph,
            item_indegree
        )

        if not item_order:
            return []

        group_items = defaultdict(list)

        for item in item_order:
            group_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(group_items[g])

        return result
        
        