class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # 기준점을 [0]로 잡고 차이를 리스트로 [0,18,2,8,1,2,3]
        # [2,3,4,4,5,10,20] 정렬 가정
        # for 0->n: if n[i] -  n[i+1] <= 1: len += 1
        #  else len = 1 -> max(len)

        nums.sort()
        if not nums:
            return 0
        len_list = []
        each_len = 1
        print(nums)
        for i,n in enumerate(nums):
            if i == len(nums)-1:
                break
            diff = abs(nums[i+1]-n)
            if diff == 1:
                each_len += 1
            elif diff > 1:
                len_list.append(each_len)
                each_len = 1
        len_list.append(each_len)

        return max(len_list) if len_list else each_len