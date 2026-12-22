class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heapq.heapify(nums)
        print(nums)
        i=0
        while i<len(nums)-k:
            heapq.heappop(nums)
        return nums[0]


        