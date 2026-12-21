class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_n = {}
        for i in range(len(nums)):
            comp = target - nums[i]
            if comp in hash_n:
                return [hash_n[comp], i]
            hash_n[nums[i]] = i
        