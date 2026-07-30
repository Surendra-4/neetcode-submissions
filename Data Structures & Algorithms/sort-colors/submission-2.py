class Solution:
    def sortColors(self, nums: List[int]) -> None:
        zero = one = 0
        for i in range(len(nums)):
            temp = nums[i]
            nums[i] = 2
            if temp < 2:
                nums[one] = 1
                one += 1
            if temp < 1:
                nums[zero] = 0
                zero += 1