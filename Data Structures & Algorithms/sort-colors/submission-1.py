class Solution:
    def sortColors(self, nums: List[int]) -> None:
        i, a, b = 0, 0, len(nums) - 1
        while i <= b:
            if nums[i] == 0:
                nums[i], nums[a] = nums[a], nums[i]
                a += 1
                i += 1
            elif nums[i] == 1:
                i += 1
            elif nums[i] == 2:
                nums[i], nums[b] = nums[b], nums[i]
                b -= 1