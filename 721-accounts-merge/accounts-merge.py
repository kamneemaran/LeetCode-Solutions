class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        graph = defaultdict(set)
        email_to_name = {}

        for account in accounts:
            name = account[0]
            first_email = account[1]

            for email in account[1:]:
                graph[first_email].add(email)
                graph[email].add(first_email)
                email_to_name[email] = name
        
        visited = set()
        res = []

        for email in graph:
            if email in visited:
                continue
            stack = [email]
            visited.add(email)
            rem_emails = []

            while stack:
                curr = stack.pop()
                rem_emails.append(curr)

                for nei in graph[curr]:
                    if nei not in visited:
                        visited.add(nei)
                        stack.append(nei)
            
            rem_emails.sort()
            res.append([email_to_name[email]] + rem_emails)
        return res
            
        
        