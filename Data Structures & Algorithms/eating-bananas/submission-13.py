class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def get_h(k):
            ret = 0
            for p in piles:
                if p%k:
                    ret += p//k+1
                else:
                    ret += p//k
            return ret

        max_k = max(piles)
        min_k = 1
        i = (max_k+min_k)//2

        while min_k < max_k:
            ret = get_h(i)
            if h < ret: # 소요시간이 목표보다 높음 -> k 높임
                min_k = i+1
                i = (max_k + min_k)//2
            else:  # 소요시간이 목표보다 낮음 -> k 낮춤
                max_k = i
                i = (min_k + max_k)//2

        return max_k
        