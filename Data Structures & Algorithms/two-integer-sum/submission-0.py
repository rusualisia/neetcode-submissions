class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            difer=target - nums[i]
            if difer in seen:
                return[seen[difer],i]
            seen[nums[i]]=i
        