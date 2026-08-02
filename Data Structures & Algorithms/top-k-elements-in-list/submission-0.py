class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for i in range(len(nums)):
            if nums[i] not in freq:
                freq[nums[i]] = 1
            else:
                freq[nums[i]] += 1

        freq = sorted(freq.items(), key=lambda item: item[1], reverse=True)
        
        result = []
        for i in range(k):
            result.append(freq[i][0])

        return result