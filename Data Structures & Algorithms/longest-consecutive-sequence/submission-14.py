class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # 기준점을 [0]로 잡고 차이를 리스트로 [0,18,2,8,1,2,3]
        # [2,3,4,4,5,10,20] 정렬 가정
        # for 0->n: if n[i] -  n[i+1] <= 1: len += 1
        #  else len = 1 -> max(len)
        hash_map = dict()
        num_set = set(nums)
        for n in nums:
            hash_map[n] = 0

        # nums.sort()
        if not nums:
            return 0
        len_list = []
        best = 1
        
        for i,n in enumerate(nums):
            if i == len(nums)-1:
                break
            
            each_len = 0
            each_n = n
            while each_n in num_set:
                num_set.remove(each_n)
                each_n += 1
                each_len += 1
            
            each_n = n-1
            while each_n in num_set:
                num_set.remove(each_n)
                each_n -= 1
                each_len += 1

            best = max(best,each_len)

            # diff = abs(nums[i+1]-n)
            # if diff == 1:
            #     each_len += 1
            # elif diff > 1:
            #     each_len = 1
            # best = max(best,each_len)

        return best