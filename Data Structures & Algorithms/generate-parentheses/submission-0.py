class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def paren(opn: int, cls: int, curr: str) -> None:
            nonlocal res, n
            if(opn == n and cls == n):
                res.append(curr)
                return
            if opn < n:
                temp = curr
                temp+="("
                paren(opn+1, cls, temp)
            if cls < opn:
                temp = curr
                temp+=")"
                paren(opn, cls+1, temp)
        paren(0, 0, "")
        return res
        