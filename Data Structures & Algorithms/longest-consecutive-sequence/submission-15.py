class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        # nums.sort()
        if not nums:
            return 0
        len_list = []
        best = 1
        
        for n in num_set:
            if n-1 in num_set:
                continue
            
            each_len = 1
            each_n = 1
            while n+each_n in num_set:
                each_n += 1
                each_len += 1

            best = max(best,each_len)

        return best