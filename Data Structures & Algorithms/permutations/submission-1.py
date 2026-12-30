class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res, sol = [], []

        def backTrack():

            if len(sol) == len(nums):
                res.append(sol.copy())
                return

            for x in nums:
                if x not in sol:
                    sol.append(x)
                    backTrack()
                    sol.pop()
            
        backTrack()
        return res