class Solution:
    def heapify(self, nums, n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n and nums[l] > nums[largest]:
            largest = l
        if r < n and nums[r] > nums[largest]:
            largest = r
        if largest != i:
            nums[largest], nums[i] = nums[i], nums[largest]
            self.heapify(nums, n, largest)


    def sortColors(self, nums: List[int]) -> None:
        n = len(nums)
        for i in range(n // 2 - 1, -1, -1):
            self.heapify(nums, n, i)

        for i in range(n - 1, 0, -1):
            nums[i], nums[0] = nums[0], nums[i]
            self.heapify(nums, i, 0)