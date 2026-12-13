class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        nums = sorted(candidates)
        res = []
        def combin(nums: List[int], target:int, s:List[int]) -> None:
            nonlocal res
            total = sum(s)
            i=0
            while i < len(nums):
                if (nums[i] > (target-total)):
                    return
                elif(nums[i] == (target-total)):
                    temp = s.copy()
                    temp.append(nums[i])
                    if temp not in res:
                        res.append(temp)
                    return
                
                temp = s.copy()
                temp.append(nums[i])
                combin(nums[i+1:], target, temp)
                i+=1
                while i<len(nums) and nums[i] == nums[i-1]:
                    i+=1
        combin(nums, target, [])
        return res
        