class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        from collections import defaultdict
        hash_map = defaultdict(int)
        for t in tasks:
            hash_map[t] += 1

        a = max(hash_map.items(), key=lambda x: x[1])
        max_count = 0
        for i in hash_map.values():
            if i == a[1]:
                max_count += 1
        
        return max((a[1]-1) * (n+1) + max_count, len(tasks))