class Solution:
    def countOfAtoms(self, formula: str) -> str:
        stack = [defaultdict(int)]
        n = len(formula)
        i = 0

        while i < n:
            if formula[i] == '(':
                stack.append(defaultdict(int))
                i += 1
            
            elif formula[i] == ')':
                i += 1
                num = 0
                
                while i < n and formula[i].isdigit():
                    num = num * 10 + int(formula[i])
                    i += 1

                if num == 0:
                    num = 1
                
                current = stack.pop()
                for element, count in current.items():
                    stack[-1][element] += count * num
            else:
                start = i
                i += 1

                while i < n and formula[i].islower():
                    i += 1
                
                element = formula[start:i]
                num = 0
                
                while i < n and formula[i].isdigit():
                    num = num * 10 + int(formula[i])
                    i += 1

                if num == 0:
                    num = 1
                stack[-1][element] += num
        result = stack.pop()

        ans = []
        for element in sorted(result):
            ans.append(element)

            if result[element] > 1:
                ans.append(str(result[element]))

        return "".join(ans)

        