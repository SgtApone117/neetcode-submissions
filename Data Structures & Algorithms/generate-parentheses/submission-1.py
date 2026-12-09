class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def backtrack(open_brackets,close_brackets,current):
            if len(current) == 2 * n:
                result.append("".join(current))
                return
            
            if open_brackets < n:
                current.append("(")
                backtrack(open_brackets+1,close_brackets,current)
                current.pop()
            if close_brackets < open_brackets:
                current.append(")")
                backtrack(open_brackets,close_brackets+1,current)
                current.pop()
        backtrack(0,0,[])
        return result
        