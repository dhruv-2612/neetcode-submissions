class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def perm(nums: List[int], curr: List[int]) -> None:
            nonlocal res
            if nums == []:
                res.append(curr)
                return
            for num in nums:
                temp = curr.copy()
                temp.append(num)
                tempNums = nums.copy()
                tempNums.remove(num)
                perm(tempNums, temp)
        perm(nums, [])
        return res

        