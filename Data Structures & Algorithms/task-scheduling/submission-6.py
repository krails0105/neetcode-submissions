class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        from collections import defaultdict, Counter
        import heapq

        heap = [-cnt for cnt in Counter(tasks).values()]
        heapq.heapify(heap) # 내림차순을 위해 음수 heap

        wait = 0
        q = deque()
        while heap or q:
            wait += 1
            
            if q and wait >= q[0][1]:
                _cnt, _time = q.popleft()
                heapq.heappush(heap,_cnt)

            if heap:
                task_count = heapq.heappop(heap)
                task_count+=1
                if task_count < 0:
                    q.append((task_count, wait + n + 1))  # 다음 cnt 위해 n + 1만큼 대기
            
        return wait

        print(Counter(tasks))
        print(heap)
        hash_map = defaultdict(int)
        for t in tasks:
            hash_map[t] += 1

        a = max(hash_map.items(), key=lambda x: x[1])
        max_count = 0
        for i in hash_map.values():
            if i == a[1]:
                max_count += 1
        
        return max((a[1]-1) * (n+1) + max_count, len(tasks))