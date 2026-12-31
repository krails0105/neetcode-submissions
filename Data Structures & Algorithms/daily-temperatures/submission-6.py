class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        ret = list()
        ret = [0] * len(temperatures)

        stack = list()
        stack.append(0)
        i = 1
        idx_map = dict()
        while i < len(temperatures):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                _t = stack.pop()
                ret[_t] = i-_t

            stack.append(i)
            i += 1
        
        # for i, _ in enumerate(temperatures):
        #     if i not in idx_map:
        #         ret.append(0)
        #     else:
        #         ret.append(idx_map[i])


        # for i, t in enumerate(temperatures):
        #     is_find = False
            
        #     for j in range(i+1, len(temperatures)):
        #         if t < temperatures[j]:
        #             ret.append(j-i)
        #             is_find = True
        #             break
        #     if not is_find:
        #         ret.append(0)

        return ret
