class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        stack = []
        res = []

        def backTrack(open, close):
            if open == close == n:
                s = ""
                for ch in stack:
                    s+=ch

                res.append(s)
                return
            
            if open < n:
                stack.append("(")
                backTrack(open + 1, close)
                stack.pop()
            
            if close < open:
                stack.append(")")
                backTrack(open, close + 1)
                stack.pop()
            
        backTrack(0, 0)
        return res
