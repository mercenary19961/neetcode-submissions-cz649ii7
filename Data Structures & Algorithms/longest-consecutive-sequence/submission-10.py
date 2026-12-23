class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_list = set(nums) # (2, 20 , 4, 10, 3, 4, 5)
        hashmap = {}
        longest = 1
        if len(nums) == 0:
            return 0
        for n in nums:
            if n - 1 not in set_list:
                current = 1
                while n + 1 in set_list:
                    current += 1
                    n += 1
                    longest = max(longest, current)
        return longest
            

