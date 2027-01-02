class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import defaultdict
        
        if len(s) == 1:
            return 1


        i = 0
        j = 1
        max_num = 0
        s_map = defaultdict(int)

        s_map[s[i]] += 1
        s_map[s[j]] += 1
        max_s_num = max(s_map[s[i]], s_map[s[j]])
        while j < len(s):
            sub_len = j-i+1
            if sub_len - max_s_num <= k: # 전체 문자 통일 가능
                # 변경된 전체 문자를 max 비교
                max_num = max(max_num, sub_len)

                if j >= len(s)-1:
                    break
                # 문자 인덱스 증가 -> 더 넓은 범위 비교
                j += 1

                # 문자 count 증가
                s_map[s[j]] += 1

                # 현재 str중 가장 큰 문자 count
                max_s_num = max(max_s_num, s_map[s[j]])
            else:
                # 통일 불가능 -> str 범위를 왼쪽부터 좁힘
                s_map[s[i]] -= 1
                i += 1
             
        print(s_map)
        print(max_num, max_s_num)
        return max_num