class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        # nums.sort()
        n = len(nums)
        used = [False] * n

        def backtrack(idx,current):
            if len(current) == n:
                result.append(list(current))
                return

            for i in range(len(nums)):
                if used[i]:
                    continue
                used[i] = True
                current.append(nums[i])
                backtrack(i+1,current)
                used[i] = False
                current.pop()
        backtrack(0,[])
        return result
