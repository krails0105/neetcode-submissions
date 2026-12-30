class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
    
        stack = []
        stack.append(0)

        output = [0] * len(temperatures)
        for idx in range(1,len(temperatures)):
            t = temperatures[idx]
            while stack:
                _idx = stack.pop() # idx
                if temperatures[_idx] >= t: # 더이상 비교할수없음 -> 다음 idx 비교
                    stack.append(_idx)
                    
                    output[_idx]=0
                    break
                else: # 비교 대상 보다 크거나 같다 -> 다음 비교 
                    output[_idx] = idx-_idx
            stack.append(idx)
        return output
