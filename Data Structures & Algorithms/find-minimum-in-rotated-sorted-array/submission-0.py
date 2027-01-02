class Solution:
    def findMin(self, nums: List[int]) -> int:
        # 0926
        import heapq

        heapq.heapify(nums)  
        return heapq.heappop(nums)  # 최솟값 꺼내기, O(log n) 