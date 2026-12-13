class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums = sorted(nums)
        n = len(nums)
        res = []
        def combin(nums: List[int], target:int, s:List[int]) -> None:
            nonlocal res, n
            total = sum(s)
            for i in range(len(nums)):
                if (nums[i] > (target-total)):
                    return
                elif(nums[i] == (target-total)):
                    # print(s, nums[i])
                    temp = s.copy()
                    temp.append(nums[i])
                    res.append(temp)
                    return
                else:
                    temp = s.copy()
                    temp.append(nums[i])
                    combin(nums[i:], target, temp)
        combin(nums, target, [])
        return res
        
        