class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        path = []
        result = []
        def is_palidrome(l,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        def backtrack(idx):
            if idx == n:
                result.append(path[:])
                return
            
            for end in range(idx,n):
                if is_palidrome(idx,end):
                    path.append(s[idx:end+1])
                    backtrack(end+1)
                    path.pop()
        backtrack(0)
        return result
