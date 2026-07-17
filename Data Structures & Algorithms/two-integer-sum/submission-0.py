class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       
        dict = {}
       
        for i, num in enumerate(nums):
            s = target - num
            if s in dict:
                return [dict[s],i]
            dict[num] = i
        