class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def sub(idx: int, nums:List[int], s:List[int]) -> None:
            nonlocal res
            if idx >= len(nums):
                res.append(s)
                return
            sub(idx+1, nums, s.copy())
            s.append(nums[idx])
            sub(idx+1, nums, s.copy())

        sub(0, nums, [])
        return res

        