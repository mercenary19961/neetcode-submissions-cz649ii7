class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zero = 0
        res = [0] * len(nums)
        for num in nums:
            if num == 0:
                zero += 1
                continue
            total *= num

        if zero > 1:
            return res

        elif zero == 1:
            res = []
            for num in nums:
                if num != 0:
                    res.append(0)
                else:
                    res.append(total)
            return res

        else:
            res = []
            div = 1
            for num in nums:
                div = total // num
                res.append(div)
            return res
        