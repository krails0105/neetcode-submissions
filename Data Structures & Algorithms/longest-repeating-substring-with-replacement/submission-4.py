class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import defaultdict
        
        if len(s) == 1:
            return 1

        max_num = 0
        s_map = defaultdict(int)
        max_s_num=0
        left=0
        for right, ch in enumerate(s):
            s_map[ch] += 1
            max_s_num = max(max_s_num, s_map[ch])

            while right-left+1 - max_s_num > k: # 전체 문자 통일 가능
                s_map[s[left]] -= 1
                left += 1
            
            max_num = max(max_num, right-left+1)
             
        print(s_map)
        print(max_num, max_s_num)
        return max_num