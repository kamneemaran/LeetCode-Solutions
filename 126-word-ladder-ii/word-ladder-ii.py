class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        wordSet = set(wordList)
        res = []
        level = {beginWord}
        parents = collections.defaultdict(list)
        visited = {beginWord}
        path = [endWord]

        while level:
            nx = set()
            for word in level:
                for i in range(len(word)):
                    for c in ascii_lowercase:
                        if c == word[i]:
                            continue
                        neww = word[:i] + c + word[i + 1:]
                        if neww in wordSet and neww not in visited:
                            nx.add(neww)
                            parents[neww].append(word)

            wordSet -= nx
            visited.update(nx)
            level = nx

        def dfs(word):
            if word == beginWord:
                res.append(path[::-1])
                return
            for parent in parents[word]:
                path.append(parent)
                dfs(parent)
                path.pop()
        dfs(endWord)
        return res
        